//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiResource, an eldritch class, which QRhiTexture is built on. Qt
//  declares it in 'rhi/qrhi.h' and hands out objects of the classes built
//  on it through public functions, as 'QSGTexture::rhiTexture()'. The dev
//  tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qbytearray.h>

//  Type QRhiResource::resourceType() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_resource_resource_type(const QRhiResource *self) {
  return static_cast<int>(self->resourceType());
}

//  void QRhiResource::destroy()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_resource_destroy(QRhiResource *self) {
  self->destroy();
}

//  void QRhiResource::deleteLater()
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_resource_delete_later(QRhiResource *self) {
  self->deleteLater();
}

//  QByteArray QRhiResource::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_rhi_resource_name(const QRhiResource *self) {
  return new QByteArray(self->name());
}

//  void QRhiResource::setName(const QByteArray &name)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_resource_set_name(
    QRhiResource *self,
    const QByteArray *name) {
  self->setName(*name);
}

//  quint64 QRhiResource::globalResourceId() const
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_resource_global_resource_id(
    const QRhiResource *self) {
  return self->globalResourceId();
}

//  QRhi *QRhiResource::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_rhi_resource_rhi(const QRhiResource *self) {
  return self->rhi();
}
