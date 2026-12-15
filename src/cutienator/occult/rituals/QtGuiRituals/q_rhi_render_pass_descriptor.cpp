//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiRenderPassDescriptor, an eldritch class: what a pass draws
//  into, as a pipeline has to know it (how many color attachments, of
//  which formats). Qt declares it in 'rhi/qrhi.h' and hands out its
//  objects by 'QRhiRenderTarget::renderPassDescriptor'. The dev tooling
//  writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>

//  bool QRhiRenderPassDescriptor::isCompatible(const
//      QRhiRenderPassDescriptor *other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_render_pass_is_compatible(
    const QRhiRenderPassDescriptor *self,
    const QRhiRenderPassDescriptor *other) {
  return self->isCompatible(other);
}

//  QRhiRenderPassDescriptor
//      *QRhiRenderPassDescriptor::newCompatibleRenderPassDescriptor()
//      const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_cute_rhi_render_pass_new_compatible(
    const QRhiRenderPassDescriptor *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  QVector<quint32> QRhiRenderPassDescriptor::serializedFormat() const
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_cute_rhi_render_pass_serialized_format(
    const QRhiRenderPassDescriptor *self) {
  return new QList<quint32>(self->serializedFormat());
}

//  virtual const QRhiNativeHandles
//      *QRhiRenderPassDescriptor::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_cute_rhi_render_pass_native_handles(
    QRhiRenderPassDescriptor *self) {
  return self->nativeHandles();
}
