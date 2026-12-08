//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qcameradevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qcameradevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qcameradevice.h>

//  QVideoFrameFormat::ColorRange QCameraFormatPrivate::getColorRange(const
//      QCameraFormat &format)
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::ColorRange ritual_ZN20QCameraFormatPrivate13getColorRangeERK13QCameraFormat(
    const QCameraFormat *format) {
  return QCameraFormatPrivate::getColorRange(*format);
}

//  QVideoFrameFormat::ColorSpace QCameraFormatPrivate::getColorSpace(const
//      QCameraFormat &format)
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::ColorSpace ritual_ZN20QCameraFormatPrivate13getColorSpaceERK13QCameraFormat(
    const QCameraFormat *format) {
  return QCameraFormatPrivate::getColorSpace(*format);
}

//  const QCameraFormatPrivate *QCameraFormatPrivate::handle(const
//      QCameraFormat &format)
extern "C" Q_DECL_EXPORT
const QCameraFormatPrivate *ritual_ZN20QCameraFormatPrivate6handleERK13QCameraFormat(
    const QCameraFormat *format) {
  return QCameraFormatPrivate::handle(*format);
}

//  QCameraFormat QCameraFormatPrivate::create()
extern "C" Q_DECL_EXPORT
QCameraFormat *ritual_ZN20QCameraFormatPrivate6createEv(
    QCameraFormatPrivate *self) {
  return new QCameraFormat(self->create());
}

//  QCameraFormatPrivate::~QCameraFormatPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCameraFormatPrivateD1Ev(QCameraFormatPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  QCameraFormatPrivate::QCameraFormatPrivate()
extern "C" Q_DECL_EXPORT
QCameraFormatPrivate *ritual_ZN20QCameraFormatPrivateC1Ev() {
  return new QCameraFormatPrivate();
}

//  QCameraFormatPrivate::QCameraFormatPrivate(const QCameraFormatPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QCameraFormatPrivate *ritual_ZN20QCameraFormatPrivateC1ERKS_(
    const QCameraFormatPrivate *other) {
  return new QCameraFormatPrivate(*other);
}

//  reads the data member QVideoFrameFormat::PixelFormat
//      QCameraFormatPrivate::pixelFormat
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::PixelFormat ritual_get_20QCameraFormatPrivate11pixelFormat(
    QCameraFormatPrivate *self) {
  return self->pixelFormat;
}

//  writes the data member QVideoFrameFormat::PixelFormat
//      QCameraFormatPrivate::pixelFormat
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraFormatPrivate11pixelFormat(
    QCameraFormatPrivate *self,
    QVideoFrameFormat::PixelFormat value) {
  self->pixelFormat = value;
}

//  reads the data member QSize QCameraFormatPrivate::resolution
extern "C" Q_DECL_EXPORT
QSize *ritual_get_20QCameraFormatPrivate10resolution(
    QCameraFormatPrivate *self) {
  return &self->resolution;
}

//  writes the data member QSize QCameraFormatPrivate::resolution
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraFormatPrivate10resolution(
    QCameraFormatPrivate *self,
    const QSize *value) {
  self->resolution = *value;
}

//  reads the data member float QCameraFormatPrivate::minFrameRate
extern "C" Q_DECL_EXPORT
float ritual_get_20QCameraFormatPrivate12minFrameRate(
    QCameraFormatPrivate *self) {
  return self->minFrameRate;
}

//  writes the data member float QCameraFormatPrivate::minFrameRate
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraFormatPrivate12minFrameRate(
    QCameraFormatPrivate *self,
    float value) {
  self->minFrameRate = value;
}

//  reads the data member float QCameraFormatPrivate::maxFrameRate
extern "C" Q_DECL_EXPORT
float ritual_get_20QCameraFormatPrivate12maxFrameRate(
    QCameraFormatPrivate *self) {
  return self->maxFrameRate;
}

//  writes the data member float QCameraFormatPrivate::maxFrameRate
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraFormatPrivate12maxFrameRate(
    QCameraFormatPrivate *self,
    float value) {
  self->maxFrameRate = value;
}

//  reads the data member QVideoFrameFormat::ColorRange
//      QCameraFormatPrivate::colorRange
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::ColorRange ritual_get_20QCameraFormatPrivate10colorRange(
    QCameraFormatPrivate *self) {
  return self->colorRange;
}

//  writes the data member QVideoFrameFormat::ColorRange
//      QCameraFormatPrivate::colorRange
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraFormatPrivate10colorRange(
    QCameraFormatPrivate *self,
    QVideoFrameFormat::ColorRange value) {
  self->colorRange = value;
}

//  reads the data member QVideoFrameFormat::ColorSpace
//      QCameraFormatPrivate::colorSpace
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::ColorSpace ritual_get_20QCameraFormatPrivate10colorSpace(
    QCameraFormatPrivate *self) {
  return self->colorSpace;
}

//  writes the data member QVideoFrameFormat::ColorSpace
//      QCameraFormatPrivate::colorSpace
extern "C" Q_DECL_EXPORT
void ritual_set_20QCameraFormatPrivate10colorSpace(
    QCameraFormatPrivate *self,
    QVideoFrameFormat::ColorSpace value) {
  self->colorSpace = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCameraFormatPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCameraFormatPrivate() {
  return new QMetaType(QMetaType::fromType<QCameraFormatPrivate>());
}
