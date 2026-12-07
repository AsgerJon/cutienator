//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the include of 'qrhivulkan_p.h' also
//  stands under '__has_include(<vulkan/vulkan.h>)', as in Qt's
//  'qvulkaninstance.h', since that header uses the types of Vulkan's own
//  header, which a machine with Qt but without Vulkan's headers lacks;
//  the include of 'qrhid3d12_p.h' also stands under
//  '__has_include(<D3D12MemAlloc.h>)', since that header includes
//  'D3D12MemAlloc.h', which Qt's kit for Windows does not ship; no ritual
//  here needs either. Kept as it is when the generator runs again.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#include <QtCore/qmath.h>
#include <QtCore/QLoggingCategory>
#include <QtCore/private/qloggingregistry_p.h>
#include <QtGui/private/qrhinull_p.h>
#ifndef QT_NO_OPENGL
#include <QtGui/private/qrhigles2_p.h>
#endif
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qrhivulkan_p.h>
#endif
#ifdef Q_OS_WIN
#include <QtGui/private/qrhid3d11_p.h>
#endif
#if defined(Q_OS_WIN) && __has_include(<D3D12MemAlloc.h>)
#include <QtGui/private/qrhid3d12_p.h>
#endif
#if QT_CONFIG(metal)
#include <QtGui/private/qrhimetal_p.h>
#endif
#include <limits>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhi.cpp, line 10256, as _ZN30QRhiResourceUpdateBatchPrivate5mergeEPS_
inline void QRhiResourceUpdateBatchPrivate::merge(QRhiResourceUpdateBatchPrivate *other)
{
    int combinedSize = activeBufferOpCount + other->activeBufferOpCount;
    if (bufferOps.size() < combinedSize)
        bufferOps.resize(combinedSize);
    for (int i = activeBufferOpCount; i < combinedSize; ++i)
        bufferOps[i] = std::move(other->bufferOps[i - activeBufferOpCount]);
    activeBufferOpCount += other->activeBufferOpCount;

    combinedSize = activeTextureOpCount + other->activeTextureOpCount;
    if (textureOps.size() < combinedSize)
        textureOps.resize(combinedSize);
    for (int i = activeTextureOpCount; i < combinedSize; ++i)
        textureOps[i] = std::move(other->textureOps[i - activeTextureOpCount]);
    activeTextureOpCount += other->activeTextureOpCount;
}

//  from src/gui/rhi/qrhi.cpp, line 10273, as _ZNK30QRhiResourceUpdateBatchPrivate18hasOptimalCapacityEv
inline bool QRhiResourceUpdateBatchPrivate::hasOptimalCapacity() const
{
    return activeBufferOpCount < BUFFER_OPS_STATIC_ALLOC - 4
            && activeTextureOpCount < TEXTURE_OPS_STATIC_ALLOC - 4;
}

//  from src/gui/rhi/qrhi.cpp, line 10279, as _ZN30QRhiResourceUpdateBatchPrivate11trimOpListsEv
inline void QRhiResourceUpdateBatchPrivate::trimOpLists()
{
    // Unlike free(), this is expected to aggressively deallocate all memory
    // used by both the buffer and texture operation lists. (i.e. using
    // squeeze() to only keep the stack prealloc of the QVLAs)
    //
    // This (e.g. just the destruction of bufferOps elements) may have a
    // non-negligible performance impact e.g. with Qt Quick with scenes where
    // there are lots of buffer operations per frame.

    activeBufferOpCount = 0;
    bufferOps.clear();
    bufferOps.squeeze();

    activeTextureOpCount = 0;
    textureOps.clear();
    textureOps.squeeze();
}
//  -----------------------------------------------------------------------

//  void QRhiResourceUpdateBatchPrivate::merge(QRhiResourceUpdateBatchPrivate
//      *other)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate5mergeEPS_(
    QRhiResourceUpdateBatchPrivate *self,
    QRhiResourceUpdateBatchPrivate *other) {
  self->merge(other);
}

//  bool QRhiResourceUpdateBatchPrivate::hasOptimalCapacity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QRhiResourceUpdateBatchPrivate18hasOptimalCapacityEv(
    const QRhiResourceUpdateBatchPrivate *self) {
  return self->hasOptimalCapacity();
}

//  void QRhiResourceUpdateBatchPrivate::trimOpLists()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate11trimOpListsEv(
    QRhiResourceUpdateBatchPrivate *self) {
  self->trimOpLists();
}

//  QRhiResourceUpdateBatchPrivate
//      *QRhiResourceUpdateBatchPrivate::get(QRhiResourceUpdateBatch *b)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate *ritual_ZN30QRhiResourceUpdateBatchPrivate3getEP23QRhiResourceUpdateBatch(
    QRhiResourceUpdateBatch *b) {
  return QRhiResourceUpdateBatchPrivate::get(b);
}

//  QRhiResourceUpdateBatchPrivate::~QRhiResourceUpdateBatchPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivateD1Ev(
    QRhiResourceUpdateBatchPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiResourceUpdateBatchPrivate::QRhiResourceUpdateBatchPrivate()
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate *ritual_ZN30QRhiResourceUpdateBatchPrivateC1Ev() {
  return new QRhiResourceUpdateBatchPrivate();
}

//  QRhiResourceUpdateBatchPrivate::QRhiResourceUpdateBatchPrivate(const
//      QRhiResourceUpdateBatchPrivate &other)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate *ritual_ZN30QRhiResourceUpdateBatchPrivateC1ERKS_(
    const QRhiResourceUpdateBatchPrivate *other) {
  return new QRhiResourceUpdateBatchPrivate(*other);
}

//  reads the data member int
//      QRhiResourceUpdateBatchPrivate::activeBufferOpCount
extern "C" Q_DECL_EXPORT
int ritual_get_30QRhiResourceUpdateBatchPrivate19activeBufferOpCount(
    QRhiResourceUpdateBatchPrivate *self) {
  return self->activeBufferOpCount;
}

//  writes the data member int
//      QRhiResourceUpdateBatchPrivate::activeBufferOpCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate19activeBufferOpCount(
    QRhiResourceUpdateBatchPrivate *self,
    int value) {
  self->activeBufferOpCount = value;
}

//  reads the data member int
//      QRhiResourceUpdateBatchPrivate::activeTextureOpCount
extern "C" Q_DECL_EXPORT
int ritual_get_30QRhiResourceUpdateBatchPrivate20activeTextureOpCount(
    QRhiResourceUpdateBatchPrivate *self) {
  return self->activeTextureOpCount;
}

//  writes the data member int
//      QRhiResourceUpdateBatchPrivate::activeTextureOpCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate20activeTextureOpCount(
    QRhiResourceUpdateBatchPrivate *self,
    int value) {
  self->activeTextureOpCount = value;
}

//  reads the data member QRhiResourceUpdateBatch *
//      QRhiResourceUpdateBatchPrivate::q
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatch *ritual_get_30QRhiResourceUpdateBatchPrivate1q(
    QRhiResourceUpdateBatchPrivate *self) {
  return self->q;
}

//  writes the data member QRhiResourceUpdateBatch *
//      QRhiResourceUpdateBatchPrivate::q
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate1q(
    QRhiResourceUpdateBatchPrivate *self,
    QRhiResourceUpdateBatch *value) {
  self->q = value;
}

//  reads the data member QRhiImplementation *
//      QRhiResourceUpdateBatchPrivate::rhi
extern "C" Q_DECL_EXPORT
QRhiImplementation *ritual_get_30QRhiResourceUpdateBatchPrivate3rhi(
    QRhiResourceUpdateBatchPrivate *self) {
  return self->rhi;
}

//  writes the data member QRhiImplementation *
//      QRhiResourceUpdateBatchPrivate::rhi
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate3rhi(
    QRhiResourceUpdateBatchPrivate *self,
    QRhiImplementation *value) {
  self->rhi = value;
}

//  reads the data member int QRhiResourceUpdateBatchPrivate::poolIndex
extern "C" Q_DECL_EXPORT
int ritual_get_30QRhiResourceUpdateBatchPrivate9poolIndex(
    QRhiResourceUpdateBatchPrivate *self) {
  return self->poolIndex;
}

//  writes the data member int QRhiResourceUpdateBatchPrivate::poolIndex
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate9poolIndex(
    QRhiResourceUpdateBatchPrivate *self,
    int value) {
  self->poolIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhi.cpp, line 35, as _Z12QRHI_LOG_RUBv
inline const QLoggingCategory &QRHI_LOG_RUB()
{
    static const QLoggingCategory category("qt.rhi.rub");
    return category;
}

//  from src/gui/rhi/qrhi.cpp, line 10208, as _ZN30QRhiResourceUpdateBatchPrivate4freeEv
inline void QRhiResourceUpdateBatchPrivate::free()
{
    Q_ASSERT(poolIndex >= 0 && rhi->resUpdPool[poolIndex] == q);

    quint32 bufferDataTotal = 0;
    quint32 bufferLargeAllocTotal = 0;
    for (const BufferOp &op : std::as_const(bufferOps)) {
        bufferDataTotal += op.data.size();
        bufferLargeAllocTotal += op.data.largeAlloc(); // alloc when > 1 KB
    }

    if (QRHI_LOG_RUB().isDebugEnabled()) {
        qDebug() << "[rub] release to pool upd.batch #" << poolIndex
                << "/ bufferOps active" << activeBufferOpCount
                << "of" << bufferOps.count()
                << "data" << bufferDataTotal
                << "largeAlloc" << bufferLargeAllocTotal
                << "textureOps active" << activeTextureOpCount
                << "of" << textureOps.count();
    }

    activeBufferOpCount = 0;
    activeTextureOpCount = 0;

    const quint64 mask = 1ULL << quint64(poolIndex);
    rhi->resUpdPoolMap &= ~mask;
    poolIndex = -1;

    // textureOps is cleared, to not keep the potentially large image pixel
    // data alive, but it is expected that the container keeps the list alloc
    // at least. Only trimOpList() goes for the more aggressive route with squeeze.
    textureOps.clear();

    // bufferOps is not touched in many cases, to allow reusing allocations
    // (incl. in the elements' QRhiBufferData) as much as possible when this
    // batch is used again in the future, which is important for performance, in
    // particular with Qt Quick where it is easy for scenes to produce lots of,
    // typically small buffer changes on every frame.
    //
    // However, ensure that even in the unlikely case of having the max number
    // of batches (64) created in resUpdPool, no more than 64 MB in total is
    // used up by buffer data just to help future reuse. For simplicity, if
    // there is more than 1 MB data -> clear. Applications with frequent, huge
    // buffer updates probably have other bottlenecks anyway.
    if (bufferLargeAllocTotal > 1024 * 1024)
        bufferOps.clear();
}

//  -----------------------------------------------------------------------

//  void QRhiResourceUpdateBatchPrivate::free()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate4freeEv(
    QRhiResourceUpdateBatchPrivate *self) {
  self->free();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiResourceUpdateBatchPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiResourceUpdateBatchPrivate() {
  return new QMetaType(QMetaType::fromType<QRhiResourceUpdateBatchPrivate>());
}
