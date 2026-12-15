//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiResourceUpdateBatch, an eldritch class. Qt declares it in
//  'rhi/qrhi.h' and hands out its objects through
//  'QRhi::nextResourceUpdateBatch()' and to the public
//  'QSGTexture::commitTextureOperations()'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtGui/qimage.h>

//  void QRhiResourceUpdateBatch::release()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_release(QRhiResourceUpdateBatch *self) {
  self->release();
}

//  void QRhiResourceUpdateBatch::merge(QRhiResourceUpdateBatch *other)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_merge(
    QRhiResourceUpdateBatch *self,
    QRhiResourceUpdateBatch *other) {
  self->merge(other);
}

//  bool QRhiResourceUpdateBatch::hasOptimalCapacity() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_batch_has_optimal_capacity(
    const QRhiResourceUpdateBatch *self) {
  return self->hasOptimalCapacity();
}

//  void QRhiResourceUpdateBatch::uploadTexture(QRhiTexture *tex, const
//      QImage &image)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_upload_texture_image(
    QRhiResourceUpdateBatch *self,
    QRhiTexture *tex,
    const QImage *image) {
  self->uploadTexture(tex, *image);
}

//  void QRhiResourceUpdateBatch::copyTexture(QRhiTexture *dst, QRhiTexture
//      *src, const QRhiTextureCopyDescription &desc), 'desc' left to Qt:
//  the whole of the first level of 'src'
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_copy_texture(
    QRhiResourceUpdateBatch *self,
    QRhiTexture *dst,
    QRhiTexture *src) {
  self->copyTexture(dst, src);
}

//  void QRhiResourceUpdateBatch::generateMips(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_generate_mips(
    QRhiResourceUpdateBatch *self,
    QRhiTexture *tex) {
  self->generateMips(tex);
}

//  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
//      quint32 offset, QByteArray data)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_update_dynamic_buffer(
    QRhiResourceUpdateBatch *self,
    QRhiBuffer *buf,
    quint32 offset,
    const QByteArray *data) {
  self->updateDynamicBuffer(buf, offset, *data);
}

//  void QRhiResourceUpdateBatch::updateDynamicBuffer(QRhiBuffer *buf,
//      quint32 offset, quint32 size, const void *data)
//  Python has made sure that the memory at 'data' holds 'size' bytes,
//  'size' being more than none. Qt copies them at once.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_update_dynamic_buffer_sized(
    QRhiResourceUpdateBatch *self,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    const void *data) {
  self->updateDynamicBuffer(buf, offset, size, data);
}

//  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
//      quint32 offset, QByteArray data)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_upload_static_buffer(
    QRhiResourceUpdateBatch *self,
    QRhiBuffer *buf,
    quint32 offset,
    const QByteArray *data) {
  self->uploadStaticBuffer(buf, offset, *data);
}

//  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
//      quint32 offset, quint32 size, const void *data)
//  Python has made sure that the memory at 'data' holds 'size' bytes,
//  'size' being more than none. Qt copies them at once.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_upload_static_buffer_sized(
    QRhiResourceUpdateBatch *self,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    const void *data) {
  self->uploadStaticBuffer(buf, offset, size, data);
}

//  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
//      QByteArray data)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_upload_static_buffer_whole(
    QRhiResourceUpdateBatch *self,
    QRhiBuffer *buf,
    const QByteArray *data) {
  self->uploadStaticBuffer(buf, *data);
}

//  void QRhiResourceUpdateBatch::uploadStaticBuffer(QRhiBuffer *buf,
//      const void *data)
//  Python has made sure that the memory at 'data' holds as many bytes as
//  the buffer. Qt copies them at once.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_upload_static_buffer_memory(
    QRhiResourceUpdateBatch *self,
    QRhiBuffer *buf,
    const void *data) {
  self->uploadStaticBuffer(buf, data);
}

//  void QRhiResourceUpdateBatch::uploadTexture(QRhiTexture *tex, const
//      QRhiTextureUploadDescription &desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_upload_texture_description(
    QRhiResourceUpdateBatch *self,
    QRhiTexture *tex,
    const QRhiTextureUploadDescription *desc) {
  self->uploadTexture(tex, *desc);
}

//  void QRhiResourceUpdateBatch::copyTexture(QRhiTexture *dst, QRhiTexture
//      *src, const QRhiTextureCopyDescription &desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_copy_texture_description(
    QRhiResourceUpdateBatch *self,
    QRhiTexture *dst,
    QRhiTexture *src,
    const QRhiTextureCopyDescription *desc) {
  self->copyTexture(dst, src, *desc);
}

//  void QRhiResourceUpdateBatch::readBackBuffer(QRhiBuffer *buf, quint32
//      offset, quint32 size, QRhiReadbackResult *result)
//  Qt keeps the address of 'result' until it has written there; Python
//  holds it as long.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_read_back_buffer(
    QRhiResourceUpdateBatch *self,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    QRhiReadbackResult *result) {
  self->readBackBuffer(buf, offset, size, result);
}

//  void QRhiResourceUpdateBatch::readBackTexture(const
//      QRhiReadbackDescription &rb, QRhiReadbackResult *result)
//  Qt keeps the address of 'result' until it has written there; Python
//  holds it as long.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_batch_read_back_texture(
    QRhiResourceUpdateBatch *self,
    const QRhiReadbackDescription *rb,
    QRhiReadbackResult *result) {
  self->readBackTexture(*rb, result);
}
