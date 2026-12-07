//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef OS
#define HAVE(WTF_FEATURE) (defined HAVE_##WTF_FEATURE && HAVE_##WTF_FEATURE)
#define OS(WTF_FEATURE) (defined WTF_OS_##WTF_FEATURE && WTF_OS_##WTF_FEATURE)
#define USE(WTF_FEATURE) (defined WTF_USE_##WTF_FEATURE && WTF_USE_##WTF_FEATURE)
#endif
#include <QtCore/private/qnumeric_p.h>
#include <QtQml/private/qv4alloca_p.h>
#include <QtQml/private/qv4engine_p.h>
#include <QtQml/private/qv4identifiertable_p.h>
#include <QtQml/private/qv4mapobject_p.h>
#include <QtQml/private/qv4mm_p.h>
#include <QtQml/private/qv4object_p.h>
#include <QtQml/private/qv4profiling_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qv4setobject_p.h>
#include <QtQml/private/qv4stackframe_p.h>
#include <QtQml/qqmlengine.h>
#include <QtCore/qalgorithms.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qmap.h>
#include <QtCore/qscopedvaluerollback.h>
#include <algorithm>
#include <chrono>
#include <cstdlib>
#ifdef V4_USE_VALGRIND
#include <valgrind/valgrind.h>
#include <valgrind/memcheck.h>
#endif
#ifdef V4_USE_HEAPTRACK
#include <heaptrack_api.h>
#endif
#if OS(QNX)
#include <sys/storage.h>   // __tls()
#endif
#if USE(PTHREADS) && HAVE(PTHREAD_NP_H)
#include <pthread_np.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 1649, as _ZN3QV413MemoryManager19CollectorStatistics4stepEPS0_
namespace QV4 {
using namespace WTF;
inline void MemoryManager::CollectorStatistics::step(MemoryManager *mm)
{
    QElapsedTimer t;
    t.start();
    mm->gcStateMachine->step();
    gcTime += t.nsecsElapsed();
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  QV4::MemoryManager::CollectorStatistics::~CollectorStatistics()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager19CollectorStatisticsD1Ev(
    QV4::MemoryManager::CollectorStatistics *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QV4::MemoryManager::CollectorStatistics::step(MemoryManager *mm)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV413MemoryManager19CollectorStatistics4stepEPS0_(
    QV4::MemoryManager::CollectorStatistics *self,
    QV4::MemoryManager *mm) {
  self->step(mm);
}

//  reads the data member qint64
//      QV4::MemoryManager::CollectorStatistics::gcTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV413MemoryManager19CollectorStatistics6gcTime(
    QV4::MemoryManager::CollectorStatistics *self) {
  return self->gcTime;
}

//  writes the data member qint64
//      QV4::MemoryManager::CollectorStatistics::gcTime
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager19CollectorStatistics6gcTime(
    QV4::MemoryManager::CollectorStatistics *self,
    qint64 value) {
  self->gcTime = value;
}

//  reads the data member size_t
//      QV4::MemoryManager::CollectorStatistics::oldUnmanagedSize
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager19CollectorStatistics16oldUnmanagedSize(
    QV4::MemoryManager::CollectorStatistics *self) {
  return self->oldUnmanagedSize;
}

//  writes the data member size_t
//      QV4::MemoryManager::CollectorStatistics::oldUnmanagedSize
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager19CollectorStatistics16oldUnmanagedSize(
    QV4::MemoryManager::CollectorStatistics *self,
    size_t value) {
  self->oldUnmanagedSize = value;
}

//  reads the data member size_t
//      QV4::MemoryManager::CollectorStatistics::regularItemsBefore
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager19CollectorStatistics18regularItemsBefore(
    QV4::MemoryManager::CollectorStatistics *self) {
  return self->regularItemsBefore;
}

//  writes the data member size_t
//      QV4::MemoryManager::CollectorStatistics::regularItemsBefore
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager19CollectorStatistics18regularItemsBefore(
    QV4::MemoryManager::CollectorStatistics *self,
    size_t value) {
  self->regularItemsBefore = value;
}

//  reads the data member size_t
//      QV4::MemoryManager::CollectorStatistics::largeItemsBefore
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager19CollectorStatistics16largeItemsBefore(
    QV4::MemoryManager::CollectorStatistics *self) {
  return self->largeItemsBefore;
}

//  writes the data member size_t
//      QV4::MemoryManager::CollectorStatistics::largeItemsBefore
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager19CollectorStatistics16largeItemsBefore(
    QV4::MemoryManager::CollectorStatistics *self,
    size_t value) {
  self->largeItemsBefore = value;
}

//  reads the data member size_t
//      QV4::MemoryManager::CollectorStatistics::oldChunks
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV413MemoryManager19CollectorStatistics9oldChunks(
    QV4::MemoryManager::CollectorStatistics *self) {
  return self->oldChunks;
}

//  writes the data member size_t
//      QV4::MemoryManager::CollectorStatistics::oldChunks
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager19CollectorStatistics9oldChunks(
    QV4::MemoryManager::CollectorStatistics *self,
    size_t value) {
  self->oldChunks = value;
}

//  reads the data member bool
//      QV4::MemoryManager::CollectorStatistics::triggeredByUnmanagedHeap
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV413MemoryManager19CollectorStatistics24triggeredByUnmanagedHeap(
    QV4::MemoryManager::CollectorStatistics *self) {
  return self->triggeredByUnmanagedHeap;
}

//  writes the data member bool
//      QV4::MemoryManager::CollectorStatistics::triggeredByUnmanagedHeap
extern "C" Q_DECL_EXPORT
void ritual_set_3QV413MemoryManager19CollectorStatistics24triggeredByUnmanagedHeap(
    QV4::MemoryManager::CollectorStatistics *self,
    bool value) {
  self->triggeredByUnmanagedHeap = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::MemoryManager::CollectorStatistics, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_MemoryManager_CollectorStatistics() {
  return new QMetaType(QMetaType::fromType<QV4::MemoryManager::CollectorStatistics>());
}
