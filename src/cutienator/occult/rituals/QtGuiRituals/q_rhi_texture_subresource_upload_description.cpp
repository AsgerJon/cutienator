//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>

//  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadDesc
//      ription()
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *ritual_ZN39QRhiTextureSubresourceUploadDescriptionC1Ev() {
  return new QRhiTextureSubresourceUploadDescription();
}

//  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadDesc
//      ription(const QImage &image)
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *ritual_ZN39QRhiTextureSubresourceUploadDescriptionC1ERK6QImage(
    const QImage *image) {
  return new QRhiTextureSubresourceUploadDescription(*image);
}

//  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadDesc
//      ription(const void *data, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *ritual_ZN39QRhiTextureSubresourceUploadDescriptionC1EPKvj(
    const void *data,
    quint32 size) {
  return new QRhiTextureSubresourceUploadDescription(data, size);
}

//  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadDesc
//      ription(const QByteArray &data)
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *ritual_ZN39QRhiTextureSubresourceUploadDescriptionC1ERK10QByteArray(
    const QByteArray *data) {
  return new QRhiTextureSubresourceUploadDescription(*data);
}

//  QImage QRhiTextureSubresourceUploadDescription::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK39QRhiTextureSubresourceUploadDescription5imageEv(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QImage(self->image());
}

//  void QRhiTextureSubresourceUploadDescription::setImage(const QImage
//      &image)
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRhiTextureSubresourceUploadDescription8setImageERK6QImage(
    QRhiTextureSubresourceUploadDescription *self,
    const QImage *image) {
  self->setImage(*image);
}

//  QByteArray QRhiTextureSubresourceUploadDescription::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK39QRhiTextureSubresourceUploadDescription4dataEv(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QByteArray(self->data());
}

//  void QRhiTextureSubresourceUploadDescription::setData(const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRhiTextureSubresourceUploadDescription7setDataERK10QByteArray(
    QRhiTextureSubresourceUploadDescription *self,
    const QByteArray *data) {
  self->setData(*data);
}

//  quint32 QRhiTextureSubresourceUploadDescription::dataStride() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK39QRhiTextureSubresourceUploadDescription10dataStrideEv(
    const QRhiTextureSubresourceUploadDescription *self) {
  return self->dataStride();
}

//  void QRhiTextureSubresourceUploadDescription::setDataStride(quint32
//      stride)
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRhiTextureSubresourceUploadDescription13setDataStrideEj(
    QRhiTextureSubresourceUploadDescription *self,
    quint32 stride) {
  self->setDataStride(stride);
}

//  QPoint QRhiTextureSubresourceUploadDescription::destinationTopLeft()
//      const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK39QRhiTextureSubresourceUploadDescription18destinationTopLeftEv(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QPoint(self->destinationTopLeft());
}

//  void QRhiTextureSubresourceUploadDescription::setDestinationTopLeft(const
//      QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRhiTextureSubresourceUploadDescription21setDestinationTopLeftERK6QPoint(
    QRhiTextureSubresourceUploadDescription *self,
    const QPoint *p) {
  self->setDestinationTopLeft(*p);
}

//  QSize QRhiTextureSubresourceUploadDescription::sourceSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK39QRhiTextureSubresourceUploadDescription10sourceSizeEv(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QSize(self->sourceSize());
}

//  void QRhiTextureSubresourceUploadDescription::setSourceSize(const QSize
//      &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRhiTextureSubresourceUploadDescription13setSourceSizeERK5QSize(
    QRhiTextureSubresourceUploadDescription *self,
    const QSize *size) {
  self->setSourceSize(*size);
}

//  QPoint QRhiTextureSubresourceUploadDescription::sourceTopLeft() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK39QRhiTextureSubresourceUploadDescription13sourceTopLeftEv(
    const QRhiTextureSubresourceUploadDescription *self) {
  return new QPoint(self->sourceTopLeft());
}

//  void QRhiTextureSubresourceUploadDescription::setSourceTopLeft(const
//      QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRhiTextureSubresourceUploadDescription16setSourceTopLeftERK6QPoint(
    QRhiTextureSubresourceUploadDescription *self,
    const QPoint *p) {
  self->setSourceTopLeft(*p);
}

//  QRhiTextureSubresourceUploadDescription::~QRhiTextureSubresourceUploadDes
//      cription()
extern "C" Q_DECL_EXPORT
void ritual_ZN39QRhiTextureSubresourceUploadDescriptionD1Ev(
    QRhiTextureSubresourceUploadDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadDesc
//      ription(const QRhiTextureSubresourceUploadDescription &other)
extern "C" Q_DECL_EXPORT
QRhiTextureSubresourceUploadDescription *ritual_ZN39QRhiTextureSubresourceUploadDescriptionC1ERKS_(
    const QRhiTextureSubresourceUploadDescription *other) {
  return new QRhiTextureSubresourceUploadDescription(*other);
}

//  reads the data member QImage
//      QRhiTextureSubresourceUploadDescription::m_image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_39QRhiTextureSubresourceUploadDescription7m_image(
    QRhiTextureSubresourceUploadDescription *self) {
  return &self->m_image;
}

//  writes the data member QImage
//      QRhiTextureSubresourceUploadDescription::m_image
extern "C" Q_DECL_EXPORT
void ritual_set_39QRhiTextureSubresourceUploadDescription7m_image(
    QRhiTextureSubresourceUploadDescription *self,
    const QImage *value) {
  self->m_image = *value;
}

//  reads the data member QByteArray
//      QRhiTextureSubresourceUploadDescription::m_data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_39QRhiTextureSubresourceUploadDescription6m_data(
    QRhiTextureSubresourceUploadDescription *self) {
  return &self->m_data;
}

//  writes the data member QByteArray
//      QRhiTextureSubresourceUploadDescription::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_39QRhiTextureSubresourceUploadDescription6m_data(
    QRhiTextureSubresourceUploadDescription *self,
    const QByteArray *value) {
  self->m_data = *value;
}

//  reads the data member quint32
//      QRhiTextureSubresourceUploadDescription::m_dataStride
extern "C" Q_DECL_EXPORT
quint32 ritual_get_39QRhiTextureSubresourceUploadDescription12m_dataStride(
    QRhiTextureSubresourceUploadDescription *self) {
  return self->m_dataStride;
}

//  writes the data member quint32
//      QRhiTextureSubresourceUploadDescription::m_dataStride
extern "C" Q_DECL_EXPORT
void ritual_set_39QRhiTextureSubresourceUploadDescription12m_dataStride(
    QRhiTextureSubresourceUploadDescription *self,
    quint32 value) {
  self->m_dataStride = value;
}

//  reads the data member QPoint
//      QRhiTextureSubresourceUploadDescription::m_destinationTopLeft
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_39QRhiTextureSubresourceUploadDescription20m_destinationTopLeft(
    QRhiTextureSubresourceUploadDescription *self) {
  return &self->m_destinationTopLeft;
}

//  writes the data member QPoint
//      QRhiTextureSubresourceUploadDescription::m_destinationTopLeft
extern "C" Q_DECL_EXPORT
void ritual_set_39QRhiTextureSubresourceUploadDescription20m_destinationTopLeft(
    QRhiTextureSubresourceUploadDescription *self,
    const QPoint *value) {
  self->m_destinationTopLeft = *value;
}

//  reads the data member QSize
//      QRhiTextureSubresourceUploadDescription::m_sourceSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_39QRhiTextureSubresourceUploadDescription12m_sourceSize(
    QRhiTextureSubresourceUploadDescription *self) {
  return &self->m_sourceSize;
}

//  writes the data member QSize
//      QRhiTextureSubresourceUploadDescription::m_sourceSize
extern "C" Q_DECL_EXPORT
void ritual_set_39QRhiTextureSubresourceUploadDescription12m_sourceSize(
    QRhiTextureSubresourceUploadDescription *self,
    const QSize *value) {
  self->m_sourceSize = *value;
}

//  reads the data member QPoint
//      QRhiTextureSubresourceUploadDescription::m_sourceTopLeft
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_39QRhiTextureSubresourceUploadDescription15m_sourceTopLeft(
    QRhiTextureSubresourceUploadDescription *self) {
  return &self->m_sourceTopLeft;
}

//  writes the data member QPoint
//      QRhiTextureSubresourceUploadDescription::m_sourceTopLeft
extern "C" Q_DECL_EXPORT
void ritual_set_39QRhiTextureSubresourceUploadDescription15m_sourceTopLeft(
    QRhiTextureSubresourceUploadDescription *self,
    const QPoint *value) {
  self->m_sourceTopLeft = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTextureSubresourceUploadDescription, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTextureSubresourceUploadDescription() {
  return new QMetaType(QMetaType::fromType<QRhiTextureSubresourceUploadDescription>());
}
