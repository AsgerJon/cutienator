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
