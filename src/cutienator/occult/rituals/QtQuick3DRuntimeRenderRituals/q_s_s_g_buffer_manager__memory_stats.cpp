//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderbuffermanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBufferManager::MemoryStats::~MemoryStats()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGBufferManager11MemoryStatsD1Ev(
    QSSGBufferManager::MemoryStats *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGBufferManager::MemoryStats::MemoryStats()
extern "C" Q_DECL_EXPORT
QSSGBufferManager::MemoryStats *ritual_ZN17QSSGBufferManager11MemoryStatsC1Ev() {
  return new QSSGBufferManager::MemoryStats();
}

//  QSSGBufferManager::MemoryStats::MemoryStats(const
//      QSSGBufferManager::MemoryStats &other)
extern "C" Q_DECL_EXPORT
QSSGBufferManager::MemoryStats *ritual_ZN17QSSGBufferManager11MemoryStatsC1ERKS0_(
    const QSSGBufferManager::MemoryStats *other) {
  return new QSSGBufferManager::MemoryStats(*other);
}

//  reads the data member quint64
//      QSSGBufferManager::MemoryStats::meshDataSize
extern "C" Q_DECL_EXPORT
quint64 ritual_get_17QSSGBufferManager11MemoryStats12meshDataSize(
    QSSGBufferManager::MemoryStats *self) {
  return self->meshDataSize;
}

//  writes the data member quint64
//      QSSGBufferManager::MemoryStats::meshDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager11MemoryStats12meshDataSize(
    QSSGBufferManager::MemoryStats *self,
    quint64 value) {
  self->meshDataSize = value;
}

//  reads the data member quint64
//      QSSGBufferManager::MemoryStats::imageDataSize
extern "C" Q_DECL_EXPORT
quint64 ritual_get_17QSSGBufferManager11MemoryStats13imageDataSize(
    QSSGBufferManager::MemoryStats *self) {
  return self->imageDataSize;
}

//  writes the data member quint64
//      QSSGBufferManager::MemoryStats::imageDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGBufferManager11MemoryStats13imageDataSize(
    QSSGBufferManager::MemoryStats *self,
    quint64 value) {
  self->imageDataSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBufferManager::MemoryStats, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBufferManager_MemoryStats() {
  return new QMetaType(QMetaType::fromType<QSSGBufferManager::MemoryStats>());
}
