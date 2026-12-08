//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, instances of templates of the class: 10. Kept
//  as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <vector>
#include <QtCore/QObject>

//  QV4::MemoryManager::MemoryManager(ExecutionEngine *engine)
extern "C" Q_DECL_EXPORT
QV4::MemoryManager *ritual_ZN3QV413MemoryManagerC1EPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *engine) {
  return new QV4::MemoryManager(engine);
}

//  QV4::MemoryManager::~MemoryManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManagerD1Ev(QV4::MemoryManager *self) {
  delete self;
}

//  std::size_t QV4::MemoryManager::align(std::size_t size)
extern "C" Q_DECL_EXPORT
std::size_t ritual_ZN3QV413MemoryManager5alignEm(std::size_t size) {
  return QV4::MemoryManager::align(size);
}

//  void QV4::MemoryManager::runGC()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager5runGCEv(QV4::MemoryManager *self) {
  self->runGC();
}

//  bool QV4::MemoryManager::tryForceGCCompletion()
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV413MemoryManager20tryForceGCCompletionEv(
    QV4::MemoryManager *self) {
  return self->tryForceGCCompletion();
}

//  void QV4::MemoryManager::runFullGC()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager9runFullGCEv(QV4::MemoryManager *self) {
  self->runFullGC();
}

//  void QV4::MemoryManager::dumpStats() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK3QV413MemoryManager9dumpStatsEv(
    const QV4::MemoryManager *self) {
  self->dumpStats();
}

//  size_t QV4::MemoryManager::getRegularItemsMem() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV413MemoryManager18getRegularItemsMemEv(
    const QV4::MemoryManager *self) {
  return self->getRegularItemsMem();
}

//  size_t QV4::MemoryManager::getAllocatedMem() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV413MemoryManager15getAllocatedMemEv(
    const QV4::MemoryManager *self) {
  return self->getAllocatedMem();
}

//  size_t QV4::MemoryManager::getLargeItemsMem() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV413MemoryManager16getLargeItemsMemEv(
    const QV4::MemoryManager *self) {
  return self->getLargeItemsMem();
}

//  void QV4::MemoryManager::changeUnmanagedHeapSizeUsage(qptrdiff delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager28changeUnmanagedHeapSizeUsageEx(
    QV4::MemoryManager *self,
    qptrdiff delta) {
  self->changeUnmanagedHeapSizeUsage(delta);
}

//  void QV4::MemoryManager::updateUnmanagedHeapSizeGCLimit()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager30updateUnmanagedHeapSizeGCLimitEv(
    QV4::MemoryManager *self) {
  self->updateUnmanagedHeapSizeGCLimit();
}

//  void QV4::MemoryManager::registerWeakMap(Heap::MapObject *map)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager15registerWeakMapEPNS_4Heap9MapObjectE(
    QV4::MemoryManager *self,
    QV4::Heap::MapObject *map) {
  self->registerWeakMap(map);
}

//  void QV4::MemoryManager::registerWeakSet(Heap::SetObject *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager15registerWeakSetEPNS_4Heap9SetObjectE(
    QV4::MemoryManager *self,
    QV4::Heap::SetObject *set) {
  self->registerWeakSet(set);
}

//  void QV4::MemoryManager::onEventLoop()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager11onEventLoopEv(QV4::MemoryManager *self) {
  self->onEventLoop();
}

//  void QV4::MemoryManager::setGCTimeLimit(int timeMs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager14setGCTimeLimitEi(
    QV4::MemoryManager *self,
    int timeMs) {
  self->setGCTimeLimit(timeMs);
}

//  MarkStack *QV4::MemoryManager::markStack()
extern "C" Q_DECL_EXPORT
QV4::MarkStack *ritual_ZN3QV413MemoryManager9markStackEv(
    QV4::MemoryManager *self) {
  return self->markStack();
}

//  std::vector<QObject *> QV4::MemoryManager::findObjectsForCompilationUnits
//      (std::vector<QQmlRefPointer<CompiledData::CompilationUnit>> &&units)
extern "C" Q_DECL_EXPORT
std::vector<QObject *> *ritual_ZN3QV413MemoryManager30findObjectsForCompilationUnitsEOSt6vectorI14QQmlRefPointerINS_12CompiledData15CompilationUnitEESaIS5_EE(
    QV4::MemoryManager *self,
    std::vector<QQmlRefPointer<QV4::CompiledData::CompilationUnit>> *units) {
  return new std::vector<QObject *>(
      self->findObjectsForCompilationUnits(
          std::move(*units)));
}

//  Heap::Base *QV4::MemoryManager::allocString(std::size_t unmanagedSize)
extern "C" Q_DECL_EXPORT
QV4::Heap::Base *ritual_ZN3QV413MemoryManager11allocStringEm(
    QV4::MemoryManager *self,
    std::size_t unmanagedSize) {
  return self->allocString(unmanagedSize);
}

//  Heap::Base *QV4::MemoryManager::allocData(std::size_t size)
extern "C" Q_DECL_EXPORT
QV4::Heap::Base *ritual_ZN3QV413MemoryManager9allocDataEm(
    QV4::MemoryManager *self,
    std::size_t size) {
  return self->allocData(size);
}

//  Heap::Object *QV4::MemoryManager::allocObjectWithMemberData(const
//      QV4::VTable *vtable, uint nMembers)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager25allocObjectWithMemberDataEPKNS_6VTableEj(
    QV4::MemoryManager *self,
    const QV4::VTable *vtable,
    uint nMembers) {
  return self->allocObjectWithMemberData(vtable, nMembers);
}

//  void QV4::MemoryManager::collectFromJSStack(MarkStack *markStack) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK3QV413MemoryManager18collectFromJSStackEPNS_9MarkStackE(
    const QV4::MemoryManager *self,
    QV4::MarkStack *markStack) {
  self->collectFromJSStack(markStack);
}

//  void QV4::MemoryManager::sweep(bool lastSweep)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager5sweepEb(
    QV4::MemoryManager *self,
    bool lastSweep) {
  self->sweep(lastSweep);
}

//  void QV4::MemoryManager::cleanupDeletedQObjectWrappersInSweep()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager36cleanupDeletedQObjectWrappersInSweepEv(
    QV4::MemoryManager *self) {
  self->cleanupDeletedQObjectWrappersInSweep();
}

//  bool QV4::MemoryManager::isAboveUnmanagedHeapLimit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV413MemoryManager25isAboveUnmanagedHeapLimitEv(
    QV4::MemoryManager *self) {
  return self->isAboveUnmanagedHeapLimit();
}

//  bool QV4::MemoryManager::shouldRunGC() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV413MemoryManager11shouldRunGCEv(
    const QV4::MemoryManager *self) {
  return self->shouldRunGC();
}

//  a std::vector<QObject *> a ritual of QV4::MemoryManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QV4_MemoryManager__std_vector_QObject(
    std::vector<QObject *> *self) {
  delete self;
}

#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4arrayobject_p.h>
#include <QtQml/private/qv4string_p.h>
#include <QtQml/private/qv4internalclass_p.h>
#include <QtQml/private/qv4scopedvalue_p.h>

//  QV4::Object::Data *QV4::MemoryManager::allocManaged<QV4::Object>(
//      std::size_t size, Heap::InternalClass *ic)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager12allocManagedINS_6ObjectEEEPNT_4DataEmPNS_4Heap13InternalClassE(
    QV4::MemoryManager *self, std::size_t size,
    QV4::Heap::InternalClass *ic) {
  return self->allocManaged<QV4::Object>(size, ic);
}

//  QV4::Object::Data *QV4::MemoryManager::allocManaged<QV4::Object>(
//      Heap::InternalClass *ic)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager12allocManagedINS_6ObjectEEEPNT_4DataEPNS_4Heap13InternalClassE(
    QV4::MemoryManager *self, QV4::Heap::InternalClass *ic) {
  return self->allocManaged<QV4::Object>(ic);
}

//  QV4::Object::Data *QV4::MemoryManager::allocManaged<QV4::Object>(
//      std::size_t size, InternalClass *ic)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager12allocManagedINS_6ObjectEEEPNT_4DataEmPNS_13InternalClassE(
    QV4::MemoryManager *self, std::size_t size, QV4::InternalClass *ic) {
  return self->allocManaged<QV4::Object>(size, ic);
}

//  QV4::Object::Data *QV4::MemoryManager::allocManaged<QV4::Object>(
//      InternalClass *ic)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager12allocManagedINS_6ObjectEEEPNT_4DataEPNS_13InternalClassE(
    QV4::MemoryManager *self, QV4::InternalClass *ic) {
  return self->allocManaged<QV4::Object>(ic);
}

//  QV4::Object::Data *QV4::MemoryManager::allocManaged<QV4::Object>(
//      std::size_t size)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager12allocManagedINS_6ObjectEEEPNT_4DataEm(
    QV4::MemoryManager *self, std::size_t size) {
  return self->allocManaged<QV4::Object>(size);
}

//  QV4::Object::Data *QV4::MemoryManager::allocManaged<QV4::Object>()
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager12allocManagedINS_6ObjectEEEPNT_4DataEv(
    QV4::MemoryManager *self) {
  return self->allocManaged<QV4::Object>();
}

//  QV4::Object::Data *QV4::MemoryManager::allocateObject<QV4::Object>(
//      Heap::InternalClass *ic)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager14allocateObjectINS_6ObjectEEEPNT_4DataEPNS_4Heap13InternalClassE(
    QV4::MemoryManager *self, QV4::Heap::InternalClass *ic) {
  return self->allocateObject<QV4::Object>(ic);
}

//  QV4::Object::Data *QV4::MemoryManager::allocateObject<QV4::Object>(
//      InternalClass *ic)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager14allocateObjectINS_6ObjectEEEPNT_4DataEPNS_13InternalClassE(
    QV4::MemoryManager *self, QV4::InternalClass *ic) {
  return self->allocateObject<QV4::Object>(ic);
}

//  QV4::Object::Data *QV4::MemoryManager::allocateObject<QV4::Object>()
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_ZN3QV413MemoryManager14allocateObjectINS_6ObjectEEEPNT_4DataEv(
    QV4::MemoryManager *self) {
  return self->allocateObject<QV4::Object>();
}

//  QV4::String::Data *QV4::MemoryManager::allocWithStringData<QV4::String,
//      const QString &>(std::size_t unmanagedSize, const QString &arg1)
extern "C" Q_DECL_EXPORT
QV4::Heap::String *ritual_ZN3QV413MemoryManager19allocWithStringDataINS_6StringERK7QStringEEPNT_4DataEmOT0_(
    QV4::MemoryManager *self, std::size_t unmanagedSize,
    const QString *arg1) {
  return self->allocWithStringData<QV4::String, const QString &>(
      unmanagedSize, *arg1);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4vtable_p.h>
#include <QtQml/private/qv4value_p.h>
#include <QtCore/qlist.h>

//  Heap::Object *QV4::MemoryManager::allocObjectWithMemberData(const
//      QList<QV4::VTable> &vtable)
extern "C" Q_DECL_EXPORT
QV4::Heap::Object *ritual_listed_ZN3QV413MemoryManager25allocObjectWithMemberDataEPKNS_6VTableEj(
    QV4::MemoryManager *self,
    const QList<QV4::VTable> *vtable) {
  return self->allocObjectWithMemberData(
      vtable->constData(), uint(vtable->size()));
}

//  reads the data member QV4::ExecutionEngine * QV4::MemoryManager::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV413MemoryManager6engine(
    QV4::MemoryManager *self) {
  return self->engine;
}

//  writes the data member QV4::ExecutionEngine * QV4::MemoryManager::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager6engine(
    QV4::MemoryManager *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  reads the data member BlockAllocator QV4::MemoryManager::blockAllocator
extern "C" Q_DECL_EXPORT
QV4::BlockAllocator *ritual_get_3QV413MemoryManager14blockAllocator(
    QV4::MemoryManager *self) {
  return &self->blockAllocator;
}

//  writes the data member BlockAllocator QV4::MemoryManager::blockAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager14blockAllocator(
    QV4::MemoryManager *self,
    const QV4::BlockAllocator *value) {
  self->blockAllocator = *value;
}

//  reads the data member BlockAllocator QV4::MemoryManager::icAllocator
extern "C" Q_DECL_EXPORT
QV4::BlockAllocator *ritual_get_3QV413MemoryManager11icAllocator(
    QV4::MemoryManager *self) {
  return &self->icAllocator;
}

//  writes the data member BlockAllocator QV4::MemoryManager::icAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager11icAllocator(
    QV4::MemoryManager *self,
    const QV4::BlockAllocator *value) {
  self->icAllocator = *value;
}

//  reads the data member HugeItemAllocator
//      QV4::MemoryManager::hugeItemAllocator
extern "C" Q_DECL_EXPORT
QV4::HugeItemAllocator *ritual_get_3QV413MemoryManager17hugeItemAllocator(
    QV4::MemoryManager *self) {
  return &self->hugeItemAllocator;
}

//  writes the data member HugeItemAllocator
//      QV4::MemoryManager::hugeItemAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager17hugeItemAllocator(
    QV4::MemoryManager *self,
    const QV4::HugeItemAllocator *value) {
  self->hugeItemAllocator = *value;
}

//  reads the data member PersistentValueStorage *
//      QV4::MemoryManager::m_persistentValues
extern "C" Q_DECL_EXPORT
QV4::PersistentValueStorage *ritual_get_3QV413MemoryManager18m_persistentValues(
    QV4::MemoryManager *self) {
  return self->m_persistentValues;
}

//  writes the data member PersistentValueStorage *
//      QV4::MemoryManager::m_persistentValues
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager18m_persistentValues(
    QV4::MemoryManager *self,
    QV4::PersistentValueStorage *value) {
  self->m_persistentValues = value;
}

//  reads the data member PersistentValueStorage *
//      QV4::MemoryManager::m_weakValues
extern "C" Q_DECL_EXPORT
QV4::PersistentValueStorage *ritual_get_3QV413MemoryManager12m_weakValues(
    QV4::MemoryManager *self) {
  return self->m_weakValues;
}

//  writes the data member PersistentValueStorage *
//      QV4::MemoryManager::m_weakValues
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager12m_weakValues(
    QV4::MemoryManager *self,
    QV4::PersistentValueStorage *value) {
  self->m_weakValues = value;
}

//  reads the data member QList<Value *>
//      QV4::MemoryManager::m_pendingFreedObjectWrapperValue
extern "C" Q_DECL_EXPORT
QList<QV4::Value *> *ritual_get_3QV413MemoryManager32m_pendingFreedObjectWrapperValue(
    QV4::MemoryManager *self) {
  return &self->m_pendingFreedObjectWrapperValue;
}

//  writes the data member QList<Value *>
//      QV4::MemoryManager::m_pendingFreedObjectWrapperValue
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager32m_pendingFreedObjectWrapperValue(
    QV4::MemoryManager *self,
    const QList<QV4::Value *> *value) {
  self->m_pendingFreedObjectWrapperValue = *value;
}

//  reads the data member Heap::MapObject * QV4::MemoryManager::weakMaps
extern "C" Q_DECL_EXPORT
QV4::Heap::MapObject *ritual_get_3QV413MemoryManager8weakMaps(
    QV4::MemoryManager *self) {
  return self->weakMaps;
}

//  writes the data member Heap::MapObject * QV4::MemoryManager::weakMaps
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager8weakMaps(
    QV4::MemoryManager *self,
    QV4::Heap::MapObject *value) {
  self->weakMaps = value;
}

//  reads the data member Heap::SetObject * QV4::MemoryManager::weakSets
extern "C" Q_DECL_EXPORT
QV4::Heap::SetObject *ritual_get_3QV413MemoryManager8weakSets(
    QV4::MemoryManager *self) {
  return self->weakSets;
}

//  writes the data member Heap::SetObject * QV4::MemoryManager::weakSets
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager8weakSets(
    QV4::MemoryManager *self,
    QV4::Heap::SetObject *value) {
  self->weakSets = value;
}

//  reads the data member ObjectsForCompilationUnit *
//      QV4::MemoryManager::m_recordedObjects
extern "C" Q_DECL_EXPORT
QV4::MemoryManager::ObjectsForCompilationUnit *ritual_get_3QV413MemoryManager17m_recordedObjects(
    QV4::MemoryManager *self) {
  return self->m_recordedObjects;
}

//  writes the data member ObjectsForCompilationUnit *
//      QV4::MemoryManager::m_recordedObjects
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager17m_recordedObjects(
    QV4::MemoryManager *self,
    QV4::MemoryManager::ObjectsForCompilationUnit *value) {
  self->m_recordedObjects = value;
}

//  reads the data member std::size_t QV4::MemoryManager::unmanagedHeapSize
extern "C" Q_DECL_EXPORT
std::size_t ritual_get_3QV413MemoryManager17unmanagedHeapSize(
    QV4::MemoryManager *self) {
  return self->unmanagedHeapSize;
}

//  writes the data member std::size_t QV4::MemoryManager::unmanagedHeapSize
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager17unmanagedHeapSize(
    QV4::MemoryManager *self,
    std::size_t value) {
  self->unmanagedHeapSize = value;
}

//  reads the data member std::size_t
//      QV4::MemoryManager::unmanagedHeapSizeGCLimit
extern "C" Q_DECL_EXPORT
std::size_t ritual_get_3QV413MemoryManager24unmanagedHeapSizeGCLimit(
    QV4::MemoryManager *self) {
  return self->unmanagedHeapSizeGCLimit;
}

//  writes the data member std::size_t
//      QV4::MemoryManager::unmanagedHeapSizeGCLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager24unmanagedHeapSizeGCLimit(
    QV4::MemoryManager *self,
    std::size_t value) {
  self->unmanagedHeapSizeGCLimit = value;
}

//  reads the data member std::size_t
//      QV4::MemoryManager::usedSlotsAfterLastFullSweep
extern "C" Q_DECL_EXPORT
std::size_t ritual_get_3QV413MemoryManager27usedSlotsAfterLastFullSweep(
    QV4::MemoryManager *self) {
  return self->usedSlotsAfterLastFullSweep;
}

//  writes the data member std::size_t
//      QV4::MemoryManager::usedSlotsAfterLastFullSweep
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager27usedSlotsAfterLastFullSweep(
    QV4::MemoryManager *self,
    std::size_t value) {
  self->usedSlotsAfterLastFullSweep = value;
}

//  reads the data member Blockness QV4::MemoryManager::gcBlocked
extern "C" Q_DECL_EXPORT
QV4::MemoryManager::Blockness ritual_get_3QV413MemoryManager9gcBlocked(
    QV4::MemoryManager *self) {
  return self->gcBlocked;
}

//  writes the data member Blockness QV4::MemoryManager::gcBlocked
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager9gcBlocked(
    QV4::MemoryManager *self,
    QV4::MemoryManager::Blockness value) {
  self->gcBlocked = value;
}

//  reads the data member bool QV4::MemoryManager::aggressiveGC
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV413MemoryManager12aggressiveGC(QV4::MemoryManager *self) {
  return self->aggressiveGC;
}

//  writes the data member bool QV4::MemoryManager::aggressiveGC
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager12aggressiveGC(
    QV4::MemoryManager *self,
    bool value) {
  self->aggressiveGC = value;
}

//  reads the data member bool QV4::MemoryManager::crossValidateIncrementalGC
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV413MemoryManager26crossValidateIncrementalGC(
    QV4::MemoryManager *self) {
  return self->crossValidateIncrementalGC;
}

//  writes the data member bool
//      QV4::MemoryManager::crossValidateIncrementalGC
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager26crossValidateIncrementalGC(
    QV4::MemoryManager *self,
    bool value) {
  self->crossValidateIncrementalGC = value;
}

#if defined(MM_STATS) || !defined(QT_NO_DEBUG)
//  reads the data member int QV4::MemoryManager::allocationCount
extern "C" Q_DECL_EXPORT
int ritual_get_3QV413MemoryManager15allocationCount(
    QV4::MemoryManager *self) {
  return self->allocationCount;
}
#endif  // defined(MM_STATS) || !defined(QT_NO_DEBUG)

#if defined(MM_STATS) || !defined(QT_NO_DEBUG)
//  writes the data member int QV4::MemoryManager::allocationCount
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager15allocationCount(
    QV4::MemoryManager *self,
    int value) {
  self->allocationCount = value;
}
#endif  // defined(MM_STATS) || !defined(QT_NO_DEBUG)

#if defined(MM_STATS) || !defined(QT_NO_DEBUG)
//  reads the data member size_t QV4::MemoryManager::lastAllocRequestedSlots
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager23lastAllocRequestedSlots(
    QV4::MemoryManager *self) {
  return self->lastAllocRequestedSlots;
}
#endif  // defined(MM_STATS) || !defined(QT_NO_DEBUG)

#if defined(MM_STATS) || !defined(QT_NO_DEBUG)
//  writes the data member size_t QV4::MemoryManager::lastAllocRequestedSlots
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager23lastAllocRequestedSlots(
    QV4::MemoryManager *self,
    size_t value) {
  self->lastAllocRequestedSlots = value;
}
#endif  // defined(MM_STATS) || !defined(QT_NO_DEBUG)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::MemoryManager, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_MemoryManager() {
  return new QMetaType(QMetaType::fromType<QV4::MemoryManager>());
}
