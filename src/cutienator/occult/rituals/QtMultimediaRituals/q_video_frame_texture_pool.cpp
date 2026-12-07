//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qvideoframetexturepool_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideoframetexturepool_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qvideoframe.h>

//  bool QVideoFrameTexturePool::texturesDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QVideoFrameTexturePool13texturesDirtyEv(
    const QVideoFrameTexturePool *self) {
  return self->texturesDirty();
}

//  const QVideoFrame &QVideoFrameTexturePool::currentFrame() const
extern "C" Q_DECL_EXPORT
QVideoFrame *ritual_ZNK22QVideoFrameTexturePool12currentFrameEv(
    const QVideoFrameTexturePool *self) {
  return new QVideoFrame(self->currentFrame());
}

//  void QVideoFrameTexturePool::setCurrentFrame(QVideoFrame frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QVideoFrameTexturePool15setCurrentFrameE11QVideoFrame(
    QVideoFrameTexturePool *self,
    const QVideoFrame *frame) {
  self->setCurrentFrame(*frame);
}

//  QVideoFrameTextures *QVideoFrameTexturePool::updateTextures(QRhi &rhi,
//      QRhiResourceUpdateBatch &rub)
extern "C" Q_DECL_EXPORT
QVideoFrameTextures *ritual_ZN22QVideoFrameTexturePool14updateTexturesER4QRhiR23QRhiResourceUpdateBatch(
    QVideoFrameTexturePool *self,
    QRhi *rhi,
    QRhiResourceUpdateBatch *rub) {
  return self->updateTextures(*rhi, *rub);
}

//  void QVideoFrameTexturePool::onFrameEndInvoked()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QVideoFrameTexturePool17onFrameEndInvokedEv(
    QVideoFrameTexturePool *self) {
  self->onFrameEndInvoked();
}

//  void QVideoFrameTexturePool::clearTextures()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QVideoFrameTexturePool13clearTexturesEv(
    QVideoFrameTexturePool *self) {
  self->clearTextures();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVideoFrameTexturePool::QVideoFrameTexturePool()
extern "C" Q_DECL_EXPORT
QVideoFrameTexturePool *ritual_ZN22QVideoFrameTexturePoolC1Ev() {
  return new QVideoFrameTexturePool();
}

//  reads the data member QVideoFrame QVideoFrameTexturePool::m_currentFrame
extern "C" Q_DECL_EXPORT
QVideoFrame *ritual_get_22QVideoFrameTexturePool14m_currentFrame(
    QVideoFrameTexturePool *self) {
  return &self->m_currentFrame;
}

//  writes the data member QVideoFrame QVideoFrameTexturePool::m_currentFrame
extern "C" Q_DECL_EXPORT
void ritual_set_22QVideoFrameTexturePool14m_currentFrame(
    QVideoFrameTexturePool *self,
    const QVideoFrame *value) {
  self->m_currentFrame = *value;
}

//  reads the data member bool QVideoFrameTexturePool::m_texturesDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_22QVideoFrameTexturePool15m_texturesDirty(
    QVideoFrameTexturePool *self) {
  return self->m_texturesDirty;
}

//  writes the data member bool QVideoFrameTexturePool::m_texturesDirty
extern "C" Q_DECL_EXPORT
void ritual_set_22QVideoFrameTexturePool15m_texturesDirty(
    QVideoFrameTexturePool *self,
    bool value) {
  self->m_texturesDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member std::optional<int>
//      QVideoFrameTexturePool::m_currentSlot
extern "C" Q_DECL_EXPORT
long long *ritual_get_22QVideoFrameTexturePool13m_currentSlot(
    QVideoFrameTexturePool *self) {
  static thread_local long long held;
  return [](const std::optional<int> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_currentSlot);
}

//  writes the data member std::optional<int>
//      QVideoFrameTexturePool::m_currentSlot
extern "C" Q_DECL_EXPORT
void ritual_set_22QVideoFrameTexturePool13m_currentSlot(
    QVideoFrameTexturePool *self,
    const long long *value) {
  self->m_currentSlot = value ? std::optional<int>(static_cast<int>(*value)) : std::optional<int>();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoFrameTexturePool, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoFrameTexturePool() {
  return new QMetaType(QMetaType::fromType<QVideoFrameTexturePool>());
}
