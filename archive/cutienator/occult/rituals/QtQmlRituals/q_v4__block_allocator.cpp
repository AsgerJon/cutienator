//  Written by hand on 2026-11-25 from
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0, from Qt's source.
//  Kept as it is when the generator runs again.
//  Qt does not export 'QV4::BlockAllocator': only its inline functions
//  and its destructor are written. Not written: the constructor (and
//  with it a Cute class), and 'allocate', 'sweep', 'freeAll' and
//  'resetBlackBits', which only Qt's own library defines. The compiler
//  refused the generated file for 'ChunkAllocator', a type Qt declares
//  in QV4 and defines only in its .cpp file: no ritual here names it.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/private/qv4mm_p.h>

//  QV4::BlockAllocator::~BlockAllocator()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414BlockAllocatorD1Ev(QV4::BlockAllocator *self) {
  delete self;
}

//  size_t QV4::BlockAllocator::binForSlots(size_t nSlots)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN3QV414BlockAllocator11binForSlotsEm(size_t nSlots) {
  return QV4::BlockAllocator::binForSlots(nSlots);
}

//  size_t QV4::BlockAllocator::totalSlots() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV414BlockAllocator10totalSlotsEv(
    const QV4::BlockAllocator *self) {
  return self->totalSlots();
}

//  size_t QV4::BlockAllocator::allocatedMem() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV414BlockAllocator12allocatedMemEv(
    const QV4::BlockAllocator *self) {
  return self->allocatedMem();
}

//  size_t QV4::BlockAllocator::usedMem() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK3QV414BlockAllocator7usedMemEv(
    const QV4::BlockAllocator *self) {
  return self->usedMem();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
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
//  Edited by hand on 2026-11-30: OS(), USE() and HAVE() as WebKit's
//  wtf/Platform.h of Qt's source has them (no Qt installs that header),
//  for the lines of qv4mm.cpp below.
#ifndef OS
#define HAVE(WTF_FEATURE) (defined HAVE_##WTF_FEATURE && HAVE_##WTF_FEATURE)
#define OS(WTF_FEATURE) (defined WTF_OS_##WTF_FEATURE && WTF_OS_##WTF_FEATURE)
#define USE(WTF_FEATURE) \
    (defined WTF_USE_##WTF_FEATURE && WTF_USE_##WTF_FEATURE)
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

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 39, as local:qv4mm.cpp:DEBUG
#if MM_DEBUG
#define DEBUG qDebug() << "MM:"
#endif  // MM_DEBUG

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 357, as _ZN3QV45Chunk14resetBlackBitsEv
namespace QV4 {
using namespace WTF;
inline void Chunk::resetBlackBits()
{
    memset(blackBitmap, 0, sizeof(blackBitmap));
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 559, as _ZN3QV414BlockAllocator14resetBlackBitsEv
namespace QV4 {
using namespace WTF;
inline void BlockAllocator::resetBlackBits()
{
    for (auto c : chunks)
        c->resetBlackBits();
}
}  // namespace QV4

//  -----------------------------------------------------------------------

//  void QV4::BlockAllocator::resetBlackBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414BlockAllocator14resetBlackBitsEv(
    QV4::BlockAllocator *self) {
  self->resetBlackBits();
}

//  QV4::BlockAllocator::BlockAllocator(const QV4::BlockAllocator &other)
extern "C" Q_DECL_EXPORT
QV4::BlockAllocator *ritual_ZN3QV414BlockAllocatorC1ERKS0_(
    const QV4::BlockAllocator *other) {
  return new QV4::BlockAllocator(*other);
}

//  reads the data member HeapItem * QV4::BlockAllocator::nextFree
extern "C" Q_DECL_EXPORT
QV4::HeapItem *ritual_get_3QV414BlockAllocator8nextFree(
    QV4::BlockAllocator *self) {
  return self->nextFree;
}

//  writes the data member HeapItem * QV4::BlockAllocator::nextFree
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414BlockAllocator8nextFree(
    QV4::BlockAllocator *self,
    QV4::HeapItem *value) {
  self->nextFree = value;
}

//  reads the data member size_t QV4::BlockAllocator::nFree
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV414BlockAllocator5nFree(QV4::BlockAllocator *self) {
  return self->nFree;
}

//  writes the data member size_t QV4::BlockAllocator::nFree
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414BlockAllocator5nFree(
    QV4::BlockAllocator *self,
    size_t value) {
  self->nFree = value;
}

//  reads the data member size_t QV4::BlockAllocator::usedSlotsAfterLastSweep
extern "C" Q_DECL_EXPORT
size_t ritual_get_3QV414BlockAllocator23usedSlotsAfterLastSweep(
    QV4::BlockAllocator *self) {
  return self->usedSlotsAfterLastSweep;
}

//  writes the data member size_t
//      QV4::BlockAllocator::usedSlotsAfterLastSweep
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414BlockAllocator23usedSlotsAfterLastSweep(
    QV4::BlockAllocator *self,
    size_t value) {
  self->usedSlotsAfterLastSweep = value;
}

//  reads the data member ExecutionEngine * QV4::BlockAllocator::engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV414BlockAllocator6engine(
    QV4::BlockAllocator *self) {
  return self->engine;
}

//  writes the data member ExecutionEngine * QV4::BlockAllocator::engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414BlockAllocator6engine(
    QV4::BlockAllocator *self,
    QV4::ExecutionEngine *value) {
  self->engine = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::BlockAllocator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_BlockAllocator() {
  return new QMetaType(QMetaType::fromType<QV4::BlockAllocator>());
}
