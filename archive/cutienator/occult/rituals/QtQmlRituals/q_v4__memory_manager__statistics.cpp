//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::MemoryManager::Statistics::~Statistics()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager10StatisticsD1Ev(
    QV4::MemoryManager::Statistics *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::MemoryManager::Statistics::Statistics()
extern "C" Q_DECL_EXPORT
QV4::MemoryManager::Statistics *ritual_ZN3QV413MemoryManager10StatisticsC1Ev() {
  return new QV4::MemoryManager::Statistics();
}

//  QV4::MemoryManager::Statistics::Statistics(const
//      QV4::MemoryManager::Statistics &other)
extern "C" Q_DECL_EXPORT
QV4::MemoryManager::Statistics *ritual_ZN3QV413MemoryManager10StatisticsC1ERKS1_(
    const QV4::MemoryManager::Statistics *other) {
  return new QV4::MemoryManager::Statistics(*other);
}

//  reads the data member size_t
//      QV4::MemoryManager::Statistics::maxAllocatedMem
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager10Statistics15maxAllocatedMem(
    QV4::MemoryManager::Statistics *self) {
  return self->maxAllocatedMem;
}

//  writes the data member size_t
//      QV4::MemoryManager::Statistics::maxAllocatedMem
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager10Statistics15maxAllocatedMem(
    QV4::MemoryManager::Statistics *self,
    size_t value) {
  self->maxAllocatedMem = value;
}

//  reads the data member size_t
//      QV4::MemoryManager::Statistics::maxUsedBeforeGC
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager10Statistics15maxUsedBeforeGC(
    QV4::MemoryManager::Statistics *self) {
  return self->maxUsedBeforeGC;
}

//  writes the data member size_t
//      QV4::MemoryManager::Statistics::maxUsedBeforeGC
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager10Statistics15maxUsedBeforeGC(
    QV4::MemoryManager::Statistics *self,
    size_t value) {
  self->maxUsedBeforeGC = value;
}

//  reads the data member size_t
//      QV4::MemoryManager::Statistics::maxUsedAfterGC
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager10Statistics14maxUsedAfterGC(
    QV4::MemoryManager::Statistics *self) {
  return self->maxUsedAfterGC;
}

//  writes the data member size_t
//      QV4::MemoryManager::Statistics::maxUsedAfterGC
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager10Statistics14maxUsedAfterGC(
    QV4::MemoryManager::Statistics *self,
    size_t value) {
  self->maxUsedAfterGC = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::MemoryManager::Statistics, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_MemoryManager_Statistics() {
  return new QMetaType(QMetaType::fromType<QV4::MemoryManager::Statistics>());
}
