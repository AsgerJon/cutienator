//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qimagevideobuffer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qimagevideobuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtMultimedia/qabstractvideobuffer.h>
#include <QtMultimedia/qvideoframeformat.h>

//  QImageVideoBuffer::QImageVideoBuffer(QImage image)
extern "C" Q_DECL_EXPORT
QImageVideoBuffer *ritual_ZN17QImageVideoBufferC1E6QImage(
    const QImage *image) {
  return new QImageVideoBuffer(*image);
}

//  MapData QImageVideoBuffer::map(QVideoFrame::MapMode mode)
extern "C" Q_DECL_EXPORT
QAbstractVideoBuffer::MapData *ritual_ZN17QImageVideoBuffer3mapEN11QVideoFrame7MapModeE(
    QImageVideoBuffer *self,
    QVideoFrame::MapMode mode) {
  return new QAbstractVideoBuffer::MapData(self->map(mode));
}

//  QVideoFrameFormat QImageVideoBuffer::format() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_ZNK17QImageVideoBuffer6formatEv(
    const QImageVideoBuffer *self) {
  return new QVideoFrameFormat(self->format());
}

//  QImage QImageVideoBuffer::underlyingImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK17QImageVideoBuffer15underlyingImageEv(
    const QImageVideoBuffer *self) {
  return new QImage(self->underlyingImage());
}

//  QImageVideoBuffer::~QImageVideoBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QImageVideoBufferD1Ev(QImageVideoBuffer *self) {
  delete self;
}

//  MapData QImageVideoBuffer::map(QVideoFrame::MapMode mode)
extern "C" Q_DECL_EXPORT
QAbstractVideoBuffer::MapData *ritual_own_ZN17QImageVideoBuffer3mapEN11QVideoFrame7MapModeE(
    QImageVideoBuffer *self,
    QVideoFrame::MapMode mode) {
  return new QAbstractVideoBuffer::MapData(
      self->QImageVideoBuffer::map(
          mode));
}

//  QVideoFrameFormat QImageVideoBuffer::format() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_own_ZNK17QImageVideoBuffer6formatEv(
    const QImageVideoBuffer *self) {
  return new QVideoFrameFormat(self->QImageVideoBuffer::format());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QImageVideoBuffer::QImageVideoBuffer(const QImageVideoBuffer &other)
extern "C" Q_DECL_EXPORT
QImageVideoBuffer *ritual_ZN17QImageVideoBufferC1ERKS_(
    const QImageVideoBuffer *other) {
  return new QImageVideoBuffer(*other);
}

//  reads the data member QImage QImageVideoBuffer::m_image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_17QImageVideoBuffer7m_image(QImageVideoBuffer *self) {
  return &self->m_image;
}

//  writes the data member QImage QImageVideoBuffer::m_image
extern "C" Q_DECL_EXPORT
void ritual_set_17QImageVideoBuffer7m_image(
    QImageVideoBuffer *self,
    const QImage *value) {
  self->m_image = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QImageVideoBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QImageVideoBuffer() {
  return new QMetaType(QMetaType::fromType<QImageVideoBuffer>());
}
