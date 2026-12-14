//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTextureSubresourceUploadDescription, the pixels for one level of one
//  layer of a texture: a QImage or bytes, with where they go and which part
//  of them is taken. Qt declares it in 'rhi/qrhi.h' and takes its objects in
//  QRhiTextureUploadEntry. The dev tooling writes no ritual file for a class
//  of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtGui/qimage.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>

//  QRhiTextureSubresourceUploadDescription::
//      QRhiTextureSubresourceUploadDescription()
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *
ritual_cute_rhi_subresource_upload_new() {
  return new QRhiTextureSubresourceUploadDescription();
}

//  QRhiTextureSubresourceUploadDescription::
//      QRhiTextureSubresourceUploadDescription(const QImage &image)
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *
ritual_cute_rhi_subresource_upload_new_of_image(
    const QImage *image) {
  return new QRhiTextureSubresourceUploadDescription(*image);
}

//  QRhiTextureSubresourceUploadDescription::
//      QRhiTextureSubresourceUploadDescription(const void *data, quint32
//      size)
//  Qt copies the 'size' bytes at 'data' at once.
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *
ritual_cute_rhi_subresource_upload_new_of_memory(
    const void *data,
    quint32 size) {
  return new QRhiTextureSubresourceUploadDescription(data, size);
}

//  QRhiTextureSubresourceUploadDescription::
//      QRhiTextureSubresourceUploadDescription(const QByteArray &data)
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *
ritual_cute_rhi_subresource_upload_new_of_data(
    const QByteArray *data) {
  return new QRhiTextureSubresourceUploadDescription(*data);
}

//  QRhiTextureSubresourceUploadDescription::
//      QRhiTextureSubresourceUploadDescription(const
//      QRhiTextureSubresourceUploadDescription &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *
ritual_cute_rhi_subresource_upload_copy(
    const QRhiTextureSubresourceUploadDescription *other) {
  return new QRhiTextureSubresourceUploadDescription(*other);
}

//  QRhiTextureSubresourceUploadDescription::
//      ~QRhiTextureSubresourceUploadDescription(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_subresource_upload_drop(
    QRhiTextureSubresourceUploadDescription *self) {
  delete self;
}

//  QImage QRhiTextureSubresourceUploadDescription::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_cute_rhi_subresource_upload_image(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QImage(self->image());
}

//  void QRhiTextureSubresourceUploadDescription::setImage(const QImage
//      &image)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_subresource_upload_set_image(
    QRhiTextureSubresourceUploadDescription *self,
    const QImage *image) {
  self->setImage(*image);
}

//  QByteArray QRhiTextureSubresourceUploadDescription::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_rhi_subresource_upload_data(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QByteArray(self->data());
}

//  void QRhiTextureSubresourceUploadDescription::setData(const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_subresource_upload_set_data(
    QRhiTextureSubresourceUploadDescription *self,
    const QByteArray *data) {
  self->setData(*data);
}

//  quint32 QRhiTextureSubresourceUploadDescription::dataStride() const
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_subresource_upload_data_stride(
    const QRhiTextureSubresourceUploadDescription *self) {
  return self->dataStride();
}

//  void QRhiTextureSubresourceUploadDescription::setDataStride(quint32
//      stride)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_subresource_upload_set_data_stride(
    QRhiTextureSubresourceUploadDescription *self,
    quint32 stride) {
  self->setDataStride(stride);
}

//  QPoint QRhiTextureSubresourceUploadDescription::destinationTopLeft()
//      const
extern "C" Q_DECL_EXPORT
QPoint *ritual_cute_rhi_subresource_upload_destination_top_left(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QPoint(self->destinationTopLeft());
}

//  void QRhiTextureSubresourceUploadDescription::setDestinationTopLeft(const
//      QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_subresource_upload_set_destination_top_left(
    QRhiTextureSubresourceUploadDescription *self,
    const QPoint *p) {
  self->setDestinationTopLeft(*p);
}

//  QSize QRhiTextureSubresourceUploadDescription::sourceSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_subresource_upload_source_size(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QSize(self->sourceSize());
}

//  void QRhiTextureSubresourceUploadDescription::setSourceSize(const QSize
//      &size)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_subresource_upload_set_source_size(
    QRhiTextureSubresourceUploadDescription *self,
    const QSize *size) {
  self->setSourceSize(*size);
}

//  QPoint QRhiTextureSubresourceUploadDescription::sourceTopLeft() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_cute_rhi_subresource_upload_source_top_left(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QPoint(self->sourceTopLeft());
}

//  void QRhiTextureSubresourceUploadDescription::setSourceTopLeft(const
//      QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_subresource_upload_set_source_top_left(
    QRhiTextureSubresourceUploadDescription *self,
    const QPoint *p) {
  self->setSourceTopLeft(*p);
}
