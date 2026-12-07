//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mmdefs_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-30 (the hand fix): the rituals the cute class calls that this
//  file lacked are added at its end, under the heading of that day: written
//  by dev_tooling.RitualGenerator, with its probe compiled as the summon
//  compiles the file, which its probe of every part at once refused. Kept as
//  it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mmdefs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  HeapItem *QV4::Chunk::realBase()
extern "C" Q_DECL_EXPORT
QV4::HeapItem *ritual_ZN3QV45Chunk8realBaseEv(QV4::Chunk *self) {
  return self->realBase();
}

//  HeapItem *QV4::Chunk::first()
extern "C" Q_DECL_EXPORT
QV4::HeapItem *ritual_ZN3QV45Chunk5firstEv(QV4::Chunk *self) {
  return self->first();
}

//  quintptr QV4::Chunk::bitForIndex(size_t index)
extern "C" Q_DECL_EXPORT
quintptr ritual_ZN3QV45Chunk11bitForIndexEm(size_t index) {
  return QV4::Chunk::bitForIndex(index);
}

//  void QV4::Chunk::setBit(quintptr *bitmap, size_t index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45Chunk6setBitEPym(quintptr *bitmap, size_t index) {
  QV4::Chunk::setBit(bitmap, index);
}

//  void QV4::Chunk::clearBit(quintptr *bitmap, size_t index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45Chunk8clearBitEPym(quintptr *bitmap, size_t index) {
  QV4::Chunk::clearBit(bitmap, index);
}

//  bool QV4::Chunk::testBit(quintptr *bitmap, size_t index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV45Chunk7testBitEPym(quintptr *bitmap, size_t index) {
  return QV4::Chunk::testBit(bitmap, index);
}

//  void QV4::Chunk::setBits(quintptr *bitmap, size_t index, size_t nBits)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45Chunk7setBitsEPymm(
    quintptr *bitmap,
    size_t index,
    size_t nBits) {
  QV4::Chunk::setBits(bitmap, index, nBits);
}

//  bool QV4::Chunk::hasNonZeroBit(quintptr *bitmap)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV45Chunk13hasNonZeroBitEPy(quintptr *bitmap) {
  return QV4::Chunk::hasNonZeroBit(bitmap);
}

//  uint QV4::Chunk::lowestNonZeroBit(quintptr *bitmap)
extern "C" Q_DECL_EXPORT
uint ritual_ZN3QV45Chunk16lowestNonZeroBitEPy(quintptr *bitmap) {
  return QV4::Chunk::lowestNonZeroBit(bitmap);
}

//  uint QV4::Chunk::nFreeSlots() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV45Chunk10nFreeSlotsEv(const QV4::Chunk *self) {
  return self->nFreeSlots();
}

//  uint QV4::Chunk::nUsedSlots() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK3QV45Chunk10nUsedSlotsEv(const QV4::Chunk *self) {
  return self->nUsedSlots();
}

//  QV4::Chunk::~Chunk()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45ChunkD1Ev(QV4::Chunk *self) {
  delete self;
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

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 252, as local:qv4mm.cpp:SDUMP
#if defined(DUMP_SWEEP)
#define SDUMP qDebug
#endif  // defined(DUMP_SWEEP)

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 357, as _ZN3QV45Chunk14resetBlackBitsEv
namespace QV4 {
using namespace WTF;
inline void Chunk::resetBlackBits()
{
    memset(blackBitmap, 0, sizeof(blackBitmap));
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 318, as _ZN3QV45Chunk7freeAllEPNS_15ExecutionEngineE
namespace QV4 {
using namespace WTF;
inline void Chunk::freeAll(ExecutionEngine *engine)
{
    HeapItem *o = realBase();
    for (uint i = 0; i < Chunk::EntriesInBitmap; ++i) {
        quintptr toFree = objectBitmap[i];
        quintptr e = extendsBitmap[i];
        while (toFree) {
            uint index = qCountTrailingZeroBits(toFree);
            quintptr bit = (static_cast<quintptr>(1) << index);

            toFree ^= bit; // mask out freed slot

            // remove all extends slots that have been freed
            // this is a bit of bit trickery.
            quintptr mask = (bit << 1) - 1; // create a mask of 1's to the right of and up to the current bit
            quintptr objmask = e | mask; // or'ing mask with e gives all ones until the end of the current object
            quintptr result = objmask + 1;
            Q_ASSERT(qCountTrailingZeroBits(result) - index != 0); // ensure we freed something
            result |= mask; // ensure we don't clear stuff to the right of the current object
            e &= result;

            HeapItem *itemToFree = o + index;
            Heap::Base *b = *itemToFree;
            if (b->internalClass->vtable->destroy) {
                b->internalClass->vtable->destroy(b);
                b->_checkIsDestroyed();
            }
#ifdef V4_USE_HEAPTRACK
            heaptrack_report_free(itemToFree);
#endif
        }
        Q_V4_PROFILE_DEALLOC(engine, (qPopulationCount(objectBitmap[i]|extendsBitmap[i])
                             - qPopulationCount(e)) * Chunk::SlotSize, Profiling::RegularItem);
        objectBitmap[i] = 0;
        extendsBitmap[i] = e;
        o += Chunk::Bits;
    }
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/memory/qv4mm.cpp, line 362, as _ZN3QV45Chunk12sortIntoBinsEPPNS_8HeapItemEj
namespace QV4 {
using namespace WTF;
inline void Chunk::sortIntoBins(HeapItem **bins, uint nBins)
{
    HeapItem *base = realBase();
#if QT_POINTER_SIZE == 8
    const int start = 0;
#else
    const int start = 1;
#endif
    uint freeSlots = 0;
    uint allocatedSlots = 0;

    for (int i = start; i < EntriesInBitmap; ++i) {
        quintptr usedSlots = (objectBitmap[i]|extendsBitmap[i]);
#if QT_POINTER_SIZE == 8
        if (!i)
            usedSlots |= (static_cast<quintptr>(1) << (HeaderSize/SlotSize)) - 1;
#endif
        allocatedSlots += qPopulationCount(usedSlots);
        while (1) {
            uint index = qCountTrailingZeroBits(usedSlots + 1);
            if (index == Bits)
                break;
            uint freeStart = i*Bits + index;
            usedSlots &= ~((static_cast<quintptr>(1) << index) - 1);
            while (!usedSlots) {
                if (++i < EntriesInBitmap) {
                    usedSlots = (objectBitmap[i]|extendsBitmap[i]);
                } else {
                    Q_ASSERT(i == EntriesInBitmap);
                    // Overflows to 0 when counting trailing zeroes above in next iteration.
                    // Then, all the bits are zeroes and we break.
                    usedSlots = std::numeric_limits<quintptr>::max();
                    break;
                }
                allocatedSlots += qPopulationCount(usedSlots);
            }
            HeapItem *freeItem = base + freeStart;

            index = qCountTrailingZeroBits(usedSlots);
            usedSlots |= (quintptr(1) << index) - 1;
            uint freeEnd = i*Bits + index;
            uint nSlots = freeEnd - freeStart;
            freeSlots += nSlots;
            Q_ASSERT(freeEnd > freeStart && freeEnd <= NumSlots);
            freeItem->freeData.availableSlots = nSlots;
            uint bin = qMin(nBins - 1, nSlots);
            freeItem->freeData.next = bins[bin];
            bins[bin] = freeItem;
        }
    }
    Q_ASSERT(freeSlots + allocatedSlots == (EntriesInBitmap - start) * 8 * sizeof(quintptr));
}
}  // namespace QV4

//  -----------------------------------------------------------------------

//  size_t QV4::Chunk::bitmapIndex(size_t index)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN3QV45Chunk11bitmapIndexEm(size_t index) {
  return QV4::Chunk::bitmapIndex(index);
}

//  void QV4::Chunk::resetBlackBits()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45Chunk14resetBlackBitsEv(QV4::Chunk *self) {
  self->resetBlackBits();
}

//  void QV4::Chunk::freeAll(ExecutionEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45Chunk7freeAllEPNS_15ExecutionEngineE(
    QV4::Chunk *self,
    QV4::ExecutionEngine *engine) {
  self->freeAll(engine);
}

//  QV4::Chunk::Chunk()
extern "C" Q_DECL_EXPORT
QV4::Chunk *ritual_ZN3QV45ChunkC1Ev() {
  return new QV4::Chunk();
}

//  QV4::Chunk::Chunk(const QV4::Chunk &other)
extern "C" Q_DECL_EXPORT
QV4::Chunk *ritual_ZN3QV45ChunkC1ERKS0_(const QV4::Chunk *other) {
  return new QV4::Chunk(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QV4::Chunk::sortIntoBins(HeapItem **bins, uint nBins)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV45Chunk12sortIntoBinsEPPNS_8HeapItemEj(
    QV4::Chunk *self,
    QV4::HeapItem **bins,
    uint nBins) {
  self->sortIntoBins(bins, nBins);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Chunk, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Chunk() {
  return new QMetaType(QMetaType::fromType<QV4::Chunk>());
}
