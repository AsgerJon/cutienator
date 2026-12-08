//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qdmabufvideobuffer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(linux_dmabuf)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qdmabufvideobuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtMultimedia/qabstractvideobuffer.h>
#include <QtCore/QSize>
#include <QtCore/QSpan>
#include <memory>

//  QtMultimediaPrivate::QDmaBufVideoBuffer::QDmaBufVideoBuffer(QVideoFrameFo
//      rmat::PixelFormat format, QSize size, QSpan<const DmaBufPlane>
//      planes, std::shared_ptr<void> keepAlive)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QDmaBufVideoBuffer *ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBufferC1EN17QVideoFrameFormat11PixelFormatE5QSize5QSpanIKNS_11DmaBufPlaneELm18446744073709551615EESt10shared_ptrIvE(
    QVideoFrameFormat::PixelFormat format,
    const QSize *size,
    const QSpan<const QtMultimediaPrivate::DmaBufPlane> *planes,
    const std::shared_ptr<void> *keepAlive) {
  return new QtMultimediaPrivate::QDmaBufVideoBuffer(
      format,
      *size,
      *planes,
      *keepAlive);
}

//  QtMultimediaPrivate::QDmaBufVideoBuffer::~QDmaBufVideoBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBufferD1Ev(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  delete self;
}

//  bool QtMultimediaPrivate::QDmaBufVideoBuffer::isDmaBuf() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QtMultimediaPrivate18QDmaBufVideoBuffer8isDmaBufEv(
    const QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  return self->isDmaBuf();
}

//  QVideoFrameTexturesUPtr
//      QtMultimediaPrivate::QDmaBufVideoBuffer::mapTextures(QRhi &rhi,
//      QVideoFrameTexturesUPtr &oldTextures)
extern "C" Q_DECL_EXPORT
QVideoFrameTexturesUPtr *ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBuffer11mapTexturesER4QRhiRSt10unique_ptrI19QVideoFrameTexturesSt14default_deleteIS4_EE(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self,
    QRhi *rhi,
    QVideoFrameTexturesUPtr *oldTextures) {
  return new QVideoFrameTexturesUPtr(self->mapTextures(*rhi, *oldTextures));
}

//  MapData QtMultimediaPrivate::QDmaBufVideoBuffer::map(QVideoFrame::MapMode
//      mode)
extern "C" Q_DECL_EXPORT
QAbstractVideoBuffer::MapData *ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBuffer3mapEN11QVideoFrame7MapModeE(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self,
    QVideoFrame::MapMode mode) {
  return new QAbstractVideoBuffer::MapData(self->map(mode));
}

//  void QtMultimediaPrivate::QDmaBufVideoBuffer::unmap()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBuffer5unmapEv(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  self->unmap();
}

//  QVideoFrameFormat::PixelFormat
//      QtMultimediaPrivate::QDmaBufVideoBuffer::pixelFormat() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::PixelFormat ritual_ZNK19QtMultimediaPrivate18QDmaBufVideoBuffer11pixelFormatEv(
    const QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  return self->pixelFormat();
}

//  QSize QtMultimediaPrivate::QDmaBufVideoBuffer::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK19QtMultimediaPrivate18QDmaBufVideoBuffer4sizeEv(
    const QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  return new QSize(self->size());
}

//  a QVideoFrameTexturesUPtr a ritual of
//      QtMultimediaPrivate::QDmaBufVideoBuffer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtMultimediaPrivate_QDmaBufVideoBuffer__QVideoFrameTexturesUPtr(
    QVideoFrameTexturesUPtr *self) {
  delete self;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(linux_dmabuf)

//  QtMultimediaPrivate::QDmaBufVideoBuffer::QDmaBufVideoBuffer(const
//      QtMultimediaPrivate::QDmaBufVideoBuffer &other)
extern "C" Q_DECL_EXPORT
QtMultimediaPrivate::QDmaBufVideoBuffer *ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBufferC1ERKS0_(
    const QtMultimediaPrivate::QDmaBufVideoBuffer *other) {
  return new QtMultimediaPrivate::QDmaBufVideoBuffer(*other);
}

//  reads the data member const QVideoFrameFormat::PixelFormat
//      QtMultimediaPrivate::QDmaBufVideoBuffer::m_format
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::PixelFormat ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer8m_format(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  return self->m_format;
}

//  reads the data member const QSize
//      QtMultimediaPrivate::QDmaBufVideoBuffer::m_size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer6m_size(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  return new QSize(self->m_size);
}

//  reads the data member const int
//      QtMultimediaPrivate::QDmaBufVideoBuffer::m_planeCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer12m_planeCount(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  return self->m_planeCount;
}

//  reads the data member QVideoFrame::MapMode
//      QtMultimediaPrivate::QDmaBufVideoBuffer::m_mapMode
extern "C" Q_DECL_EXPORT
QVideoFrame::MapMode ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer9m_mapMode(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self) {
  return self->m_mapMode;
}

//  writes the data member QVideoFrame::MapMode
//      QtMultimediaPrivate::QDmaBufVideoBuffer::m_mapMode
extern "C" Q_DECL_EXPORT
void ritual_set_19QtMultimediaPrivate18QDmaBufVideoBuffer9m_mapMode(
    QtMultimediaPrivate::QDmaBufVideoBuffer *self,
    QVideoFrame::MapMode value) {
  self->m_mapMode = value;
}

#endif  // QT_CONFIG(linux_dmabuf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(linux_dmabuf)

//  the QMetaType of QtMultimediaPrivate::QDmaBufVideoBuffer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMultimediaPrivate_QDmaBufVideoBuffer() {
  return new QMetaType(QMetaType::fromType<QtMultimediaPrivate::QDmaBufVideoBuffer>());
}

#endif  // QT_CONFIG(linux_dmabuf)
