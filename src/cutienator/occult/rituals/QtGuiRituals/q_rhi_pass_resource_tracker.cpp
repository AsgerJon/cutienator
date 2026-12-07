//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: 'qrhivulkan_p.h' is included only
//  where Vulkan's 'vulkan/vulkan.h' is there too, checked by
//  '__has_include' as Qt's 'qvulkaninstance.h' checks it, since
//  without it that header fails on 'VkBuffer', and 'qrhid3d12_p.h'
//  only where the 'D3D12MemAlloc.h' it includes is there, which Qt's
//  Windows kit does not carry; nothing here uses either. Kept as it
//  is when the generator runs again.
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
#if __has_include(<D3D12MemAlloc.h>)
#include <QtGui/private/qrhid3d12_p.h>
#endif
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

//  from src/gui/rhi/qrhi.cpp, line 12088, as _ZNK23QRhiPassResourceTracker7isEmptyEv
inline bool QRhiPassResourceTracker::isEmpty() const
{
    return m_buffers.isEmpty() && m_textures.isEmpty();
}

//  from src/gui/rhi/qrhi.cpp, line 12093, as _ZN23QRhiPassResourceTracker5resetEv
inline void QRhiPassResourceTracker::reset()
{
    m_buffers.clear();
    m_textures.clear();
}

//  from src/gui/rhi/qrhi.cpp, line 12179, as _ZN23QRhiPassResourceTracker24toPassTrackerBufferStageE6QFlagsIN25QRhiShaderResourceBinding9StageFlagEE
inline QRhiPassResourceTracker::BufferStage QRhiPassResourceTracker::toPassTrackerBufferStage(QRhiShaderResourceBinding::StageFlags stages)
{
    // pick the earlier stage (as this is going to be dstAccessMask)
    if (stages.testFlag(QRhiShaderResourceBinding::VertexStage))
        return QRhiPassResourceTracker::BufVertexStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationControlStage))
        return QRhiPassResourceTracker::BufTCStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationEvaluationStage))
        return QRhiPassResourceTracker::BufTEStage;
    if (stages.testFlag(QRhiShaderResourceBinding::FragmentStage))
        return QRhiPassResourceTracker::BufFragmentStage;
    if (stages.testFlag(QRhiShaderResourceBinding::ComputeStage))
        return QRhiPassResourceTracker::BufComputeStage;
    if (stages.testFlag(QRhiShaderResourceBinding::GeometryStage))
        return QRhiPassResourceTracker::BufGeometryStage;

    Q_UNREACHABLE_RETURN(QRhiPassResourceTracker::BufVertexStage);
}

//  from src/gui/rhi/qrhi.cpp, line 12198, as _ZN23QRhiPassResourceTracker25toPassTrackerTextureStageE6QFlagsIN25QRhiShaderResourceBinding9StageFlagEE
inline QRhiPassResourceTracker::TextureStage QRhiPassResourceTracker::toPassTrackerTextureStage(QRhiShaderResourceBinding::StageFlags stages)
{
    // pick the earlier stage (as this is going to be dstAccessMask)
    if (stages.testFlag(QRhiShaderResourceBinding::VertexStage))
        return QRhiPassResourceTracker::TexVertexStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationControlStage))
        return QRhiPassResourceTracker::TexTCStage;
    if (stages.testFlag(QRhiShaderResourceBinding::TessellationEvaluationStage))
        return QRhiPassResourceTracker::TexTEStage;
    if (stages.testFlag(QRhiShaderResourceBinding::FragmentStage))
        return QRhiPassResourceTracker::TexFragmentStage;
    if (stages.testFlag(QRhiShaderResourceBinding::ComputeStage))
        return QRhiPassResourceTracker::TexComputeStage;
    if (stages.testFlag(QRhiShaderResourceBinding::GeometryStage))
        return QRhiPassResourceTracker::TexGeometryStage;

    Q_UNREACHABLE_RETURN(QRhiPassResourceTracker::TexVertexStage);
}

//  from src/gui/rhi/qrhi.cpp, line 12099, as local:qrhi.cpp:earlierStage
static inline QRhiPassResourceTracker::BufferStage earlierStage(QRhiPassResourceTracker::BufferStage a,
                                                                QRhiPassResourceTracker::BufferStage b)
{
    return QRhiPassResourceTracker::BufferStage(qMin(int(a), int(b)));
}

//  from src/gui/rhi/qrhi.cpp, line 12132, as local:qrhi.cpp:earlierStage@12132
static inline QRhiPassResourceTracker::TextureStage earlierStage(QRhiPassResourceTracker::TextureStage a,
                                                                 QRhiPassResourceTracker::TextureStage b)
{
    return QRhiPassResourceTracker::TextureStage(qMin(int(a), int(b)));
}

//  from src/gui/rhi/qrhi.cpp, line 12138, as local:qrhi.cpp:isImageLoadStore
static inline bool isImageLoadStore(QRhiPassResourceTracker::TextureAccess access)
{
    return access == QRhiPassResourceTracker::TexStorageLoad
            || access == QRhiPassResourceTracker::TexStorageStore
            || access == QRhiPassResourceTracker::TexStorageLoadStore;
}

//  from src/gui/rhi/qrhi.cpp, line 12105, as _ZN23QRhiPassResourceTracker14registerBufferEP10QRhiBufferiPNS_12BufferAccessEPNS_11BufferStageERKNS_10UsageStateE
inline void QRhiPassResourceTracker::registerBuffer(QRhiBuffer *buf, int slot, BufferAccess *access, BufferStage *stage,
                                             const UsageState &state)
{
    auto it = m_buffers.find(buf);
    if (it != m_buffers.end()) {
        Buffer &b = it->second;
        if (Q_UNLIKELY(b.access != *access)) {
            const QByteArray name = buf->name();
            qWarning("Buffer %p (%s) used with different accesses within the same pass, this is not allowed.",
                     buf, name.constData());
            return;
        }
        if (b.stage != *stage) {
            b.stage = earlierStage(b.stage, *stage);
            *stage = b.stage;
        }
        return;
    }

    Buffer b;
    b.slot = slot;
    b.access = *access;
    b.stage = *stage;
    b.stateAtPassBegin = state; // first use -> initial state
    m_buffers.insert(buf, b);
}

//  from src/gui/rhi/qrhi.cpp, line 12145, as _ZN23QRhiPassResourceTracker15registerTextureEP11QRhiTexturePNS_13TextureAccessEPNS_12TextureStageERKNS_10UsageStateE
inline void QRhiPassResourceTracker::registerTexture(QRhiTexture *tex, TextureAccess *access, TextureStage *stage,
                                              const UsageState &state)
{
    auto it = m_textures.find(tex);
    if (it != m_textures.end()) {
        Texture &t = it->second;
        if (t.access != *access) {
            // Different subresources of a texture may be used for both load
            // and store in the same pass. (think reading from one mip level
            // and writing to another one in a compute shader) This we can
            // handle by treating the entire resource as read-write.
            if (Q_LIKELY(isImageLoadStore(t.access) && isImageLoadStore(*access))) {
                t.access = QRhiPassResourceTracker::TexStorageLoadStore;
                *access = t.access;
            } else {
                const QByteArray name = tex->name();
                qWarning("Texture %p (%s) used with different accesses within the same pass, this is not allowed.",
                         tex, name.constData());
            }
        }
        if (t.stage != *stage) {
            t.stage = earlierStage(t.stage, *stage);
            *stage = t.stage;
        }
        return;
    }

    Texture t;
    t.access = *access;
    t.stage = *stage;
    t.stateAtPassBegin = state; // first use -> initial state
    m_textures.insert(tex, t);
}
//  -----------------------------------------------------------------------

//  bool QRhiPassResourceTracker::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QRhiPassResourceTracker7isEmptyEv(
    const QRhiPassResourceTracker *self) {
  return self->isEmpty();
}

//  void QRhiPassResourceTracker::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiPassResourceTracker5resetEv(
    QRhiPassResourceTracker *self) {
  self->reset();
}

//  BufferStage QRhiPassResourceTracker::toPassTrackerBufferStage(QRhiShaderR
//      esourceBinding::StageFlags stages)
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::BufferStage ritual_ZN23QRhiPassResourceTracker24toPassTrackerBufferStageE6QFlagsIN25QRhiShaderResourceBinding9StageFlagEE(
    int stages) {
  return QRhiPassResourceTracker::toPassTrackerBufferStage(
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stages));
}

//  TextureStage QRhiPassResourceTracker::toPassTrackerTextureStage(QRhiShade
//      rResourceBinding::StageFlags stages)
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::TextureStage ritual_ZN23QRhiPassResourceTracker25toPassTrackerTextureStageE6QFlagsIN25QRhiShaderResourceBinding9StageFlagEE(
    int stages) {
  return QRhiPassResourceTracker::toPassTrackerTextureStage(
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stages));
}

//  QRhiPassResourceTracker::~QRhiPassResourceTracker()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiPassResourceTrackerD1Ev(QRhiPassResourceTracker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiPassResourceTracker::QRhiPassResourceTracker()
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker *ritual_ZN23QRhiPassResourceTrackerC1Ev() {
  return new QRhiPassResourceTracker();
}

//  QRhiPassResourceTracker::QRhiPassResourceTracker(const
//      QRhiPassResourceTracker &other)
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker *ritual_ZN23QRhiPassResourceTrackerC1ERKS_(
    const QRhiPassResourceTracker *other) {
  return new QRhiPassResourceTracker(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  void QRhiPassResourceTracker::registerBuffer(QRhiBuffer *buf, int slot,
//      BufferAccess *access, BufferStage *stage, const UsageState &state)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiPassResourceTracker14registerBufferEP10QRhiBufferiPNS_12BufferAccessEPNS_11BufferStageERKNS_10UsageStateE(
    QRhiPassResourceTracker *self,
    QRhiBuffer *buf,
    int slot,
    QRhiPassResourceTracker::BufferAccess *access,
    QRhiPassResourceTracker::BufferStage *stage,
    const QRhiPassResourceTracker::UsageState *state) {
  self->registerBuffer(buf, slot, access, stage, *state);
}

//  void QRhiPassResourceTracker::registerTexture(QRhiTexture *tex,
//      TextureAccess *access, TextureStage *stage, const UsageState &state)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiPassResourceTracker15registerTextureEP11QRhiTexturePNS_13TextureAccessEPNS_12TextureStageERKNS_10UsageStateE(
    QRhiPassResourceTracker *self,
    QRhiTexture *tex,
    QRhiPassResourceTracker::TextureAccess *access,
    QRhiPassResourceTracker::TextureStage *stage,
    const QRhiPassResourceTracker::UsageState *state) {
  self->registerTexture(tex, access, stage, *state);
}

//  const QVarLengthFlatMap<QRhiBuffer *, Buffer, 12>
//      &QRhiPassResourceTracker::buffers() const
extern "C" Q_DECL_EXPORT
const QVarLengthFlatMap<QRhiBuffer *, QRhiPassResourceTracker::Buffer, 12> *ritual_ZNK23QRhiPassResourceTracker7buffersEv(
    const QRhiPassResourceTracker *self) {
  return &(self->buffers());
}

//  const QVarLengthFlatMap<QRhiTexture *, Texture, 12>
//      &QRhiPassResourceTracker::textures() const
extern "C" Q_DECL_EXPORT
const QVarLengthFlatMap<QRhiTexture *, QRhiPassResourceTracker::Texture, 12> *ritual_ZNK23QRhiPassResourceTracker8texturesEv(
    const QRhiPassResourceTracker *self) {
  return &(self->textures());
}

//  QList<QRhiPassResourceTracker>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiPassResourceTracker> *ritual_list_make_QRhiPassResourceTracker() {
  return new QList<QRhiPassResourceTracker>();
}

//  void QList<QRhiPassResourceTracker>::append(const QRhiPassResourceTracker
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiPassResourceTracker(
    QList<QRhiPassResourceTracker> *self,
    const QRhiPassResourceTracker *element) {
  self->append(*element);
}

//  qsizetype QList<QRhiPassResourceTracker>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiPassResourceTracker(
    const QList<QRhiPassResourceTracker> *self) {
  return self->size();
}

//  const QRhiPassResourceTracker
//      &QList<QRhiPassResourceTracker>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker *ritual_list_at_QRhiPassResourceTracker(
    const QList<QRhiPassResourceTracker> *self,
    long long index) {
  return new QRhiPassResourceTracker(self->at(index));
}

//  QList<QRhiPassResourceTracker>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiPassResourceTracker(
    QList<QRhiPassResourceTracker> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiPassResourceTracker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiPassResourceTracker() {
  return new QMetaType(QMetaType::fromType<QRhiPassResourceTracker>());
}

//  the QMetaType of QList<QRhiPassResourceTracker>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiPassResourceTracker() {
  return new QMetaType(QMetaType::fromType<QList<QRhiPassResourceTracker>>());
}

//  the QMetaSequence of QList<QRhiPassResourceTracker>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiPassResourceTracker() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiPassResourceTracker>>());
}
