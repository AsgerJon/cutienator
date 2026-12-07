//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qvideoframe_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: added by hand, instances of templates of
//  the class: 4. Edited by hand on 2026-11-30: for Apple systems the
//  destructor of QExplicitlySharedDataPointer<QVideoFramePrivate> is taken
//  from qvideoframe.cpp (QT_DEFINE_QESDP_SPECIALIZATION_DTOR), which Qt's
//  library for macOS carries under no name (see the block after the
//  includes). Kept as it is when the generator runs again.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideoframe_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qvideoframe.h>
#include <memory>

#if defined(Q_OS_APPLE)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Taken by hand on 2026-11-30 for Apple systems: qvideoframe.h declares
//  this destructor and qvideoframe.cpp defines it, but Qt's library for
//  macOS carries it under no name (Linux's exports it); this is the one
//  definition of it in the target file there.

//  from ../qtmultimedia/src/multimedia/video/qvideoframe.cpp, line 25, taken by hand
QT_DEFINE_QESDP_SPECIALIZATION_DTOR(QVideoFramePrivate);
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_APPLE)

//  QVideoFramePrivate::QVideoFramePrivate()
extern "C" Q_DECL_EXPORT
QVideoFramePrivate *ritual_ZN18QVideoFramePrivateC1Ev() {
  return new QVideoFramePrivate();
}

//  QVideoFramePrivate::~QVideoFramePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QVideoFramePrivateD1Ev(QVideoFramePrivate *self) {
  delete self;
}

//  QVideoFramePrivate *QVideoFramePrivate::handle(QVideoFrame &frame)
extern "C" Q_DECL_EXPORT
QVideoFramePrivate *ritual_ZN18QVideoFramePrivate6handleER11QVideoFrame(
    QVideoFrame *frame) {
  return QVideoFramePrivate::handle(*frame);
}

//  QHwVideoBuffer *QVideoFramePrivate::hwBuffer(const QVideoFrame &frame)
extern "C" Q_DECL_EXPORT
QHwVideoBuffer *ritual_ZN18QVideoFramePrivate8hwBufferERK11QVideoFrame(
    const QVideoFrame *frame) {
  return QVideoFramePrivate::hwBuffer(*frame);
}

//  bool QVideoFramePrivate::hasDmaBuf(const QVideoFrame &frame)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QVideoFramePrivate9hasDmaBufERK11QVideoFrame(
    const QVideoFrame *frame) {
  return QVideoFramePrivate::hasDmaBuf(*frame);
}

//  QAbstractVideoBuffer *QVideoFramePrivate::buffer(const QVideoFrame
//      &frame)
extern "C" Q_DECL_EXPORT
QAbstractVideoBuffer *ritual_ZN18QVideoFramePrivate6bufferERK11QVideoFrame(
    const QVideoFrame *frame) {
  return QVideoFramePrivate::buffer(*frame);
}

//  QVideoFrame QVideoFramePrivate::adoptThisByVideoFrame()
extern "C" Q_DECL_EXPORT
QVideoFrame *ritual_ZN18QVideoFramePrivate21adoptThisByVideoFrameEv(
    QVideoFramePrivate *self) {
  return new QVideoFrame(self->adoptThisByVideoFrame());
}

//  template <typename Buffer = QAbstractVideoBuffer>
//  QVideoFramePrivate::QVideoFramePrivate<QAbstractVideoBuffer>(
//      QVideoFrameFormat format,
//      std::unique_ptr<QAbstractVideoBuffer> buffer)
extern "C" Q_DECL_EXPORT
QVideoFramePrivate * ritual_ZN18QVideoFramePrivateC2I20QAbstractVideoBufferEE17QVideoFrameFormatSt10unique_ptrIT_St14default_deleteIS4_EE(const QVideoFrameFormat *format,
    QAbstractVideoBuffer *buffer) {
  return new QVideoFramePrivate(
      *format, std::unique_ptr<QAbstractVideoBuffer>(buffer));
}

//  template <typename Buffer = QAbstractVideoBuffer>
//  QVideoFramePrivate::QVideoFramePrivate<QHwVideoBuffer>(
//      QVideoFrameFormat format,
//      std::unique_ptr<QHwVideoBuffer> buffer)
extern "C" Q_DECL_EXPORT
QVideoFramePrivate * ritual_ZN18QVideoFramePrivateC2I14QHwVideoBufferEE17QVideoFrameFormatSt10unique_ptrIT_St14default_deleteIS4_EE(const QVideoFrameFormat *format,
    QHwVideoBuffer *buffer) {
  return new QVideoFramePrivate(
      *format, std::unique_ptr<QHwVideoBuffer>(buffer));
}

//  template <typename Buffer>
//  static QVideoFrame QVideoFramePrivate::createFrame<QAbstractVideoBuffer>(
//      std::unique_ptr<QAbstractVideoBuffer> buffer,
//      QVideoFrameFormat format)
extern "C" Q_DECL_EXPORT
QVideoFrame * ritual_ZN18QVideoFramePrivate11createFrameI20QAbstractVideoBufferEE11QVideoFrameSt10unique_ptrIT_St14default_deleteIS4_EE17QVideoFrameFormat(QAbstractVideoBuffer *buffer,
    const QVideoFrameFormat *format) {
  return new QVideoFrame(
      QVideoFramePrivate::createFrame<QAbstractVideoBuffer>(
      std::unique_ptr<QAbstractVideoBuffer>(buffer), *format));
}

//  template <typename Buffer>
//  static QVideoFrame QVideoFramePrivate::createFrame<QHwVideoBuffer>(
//      std::unique_ptr<QHwVideoBuffer> buffer, QVideoFrameFormat format)
extern "C" Q_DECL_EXPORT
QVideoFrame * ritual_ZN18QVideoFramePrivate11createFrameI14QHwVideoBufferEE11QVideoFrameSt10unique_ptrIT_St14default_deleteIS4_EE17QVideoFrameFormat(QHwVideoBuffer *buffer,
    const QVideoFrameFormat *format) {
  return new QVideoFrame(QVideoFramePrivate::createFrame<QHwVideoBuffer>(
      std::unique_ptr<QHwVideoBuffer>(buffer), *format));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtMultimedia/qabstractvideobuffer.h>
#include <QtMultimedia/qvideoframeformat.h>
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtMultimedia/private/qvideotransformation_p.h>

//  reads the data member qint64 QVideoFramePrivate::startTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QVideoFramePrivate9startTime(QVideoFramePrivate *self) {
  return self->startTime;
}

//  writes the data member qint64 QVideoFramePrivate::startTime
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate9startTime(
    QVideoFramePrivate *self,
    qint64 value) {
  self->startTime = value;
}

//  reads the data member qint64 QVideoFramePrivate::endTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_18QVideoFramePrivate7endTime(QVideoFramePrivate *self) {
  return self->endTime;
}

//  writes the data member qint64 QVideoFramePrivate::endTime
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate7endTime(
    QVideoFramePrivate *self,
    qint64 value) {
  self->endTime = value;
}

//  reads the data member QAbstractVideoBuffer::MapData
//      QVideoFramePrivate::mapData
extern "C" Q_DECL_EXPORT
QAbstractVideoBuffer::MapData *ritual_get_18QVideoFramePrivate7mapData(
    QVideoFramePrivate *self) {
  return &self->mapData;
}

//  writes the data member QAbstractVideoBuffer::MapData
//      QVideoFramePrivate::mapData
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate7mapData(
    QVideoFramePrivate *self,
    const QAbstractVideoBuffer::MapData *value) {
  self->mapData = *value;
}

//  reads the data member QVideoFrame::MapMode QVideoFramePrivate::mapMode
extern "C" Q_DECL_EXPORT
QVideoFrame::MapMode ritual_get_18QVideoFramePrivate7mapMode(
    QVideoFramePrivate *self) {
  return self->mapMode;
}

//  writes the data member QVideoFrame::MapMode QVideoFramePrivate::mapMode
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate7mapMode(
    QVideoFramePrivate *self,
    QVideoFrame::MapMode value) {
  self->mapMode = value;
}

//  reads the data member QVideoFrameFormat QVideoFramePrivate::format
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_get_18QVideoFramePrivate6format(
    QVideoFramePrivate *self) {
  return &self->format;
}

//  writes the data member QVideoFrameFormat QVideoFramePrivate::format
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate6format(
    QVideoFramePrivate *self,
    const QVideoFrameFormat *value) {
  self->format = *value;
}

//  reads the data member QHwVideoBuffer * QVideoFramePrivate::hwVideoBuffer
extern "C" Q_DECL_EXPORT
QHwVideoBuffer *ritual_get_18QVideoFramePrivate13hwVideoBuffer(
    QVideoFramePrivate *self) {
  return self->hwVideoBuffer;
}

//  writes the data member QHwVideoBuffer * QVideoFramePrivate::hwVideoBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate13hwVideoBuffer(
    QVideoFramePrivate *self,
    QHwVideoBuffer *value) {
  self->hwVideoBuffer = value;
}

//  reads the data member int QVideoFramePrivate::mappedCount
extern "C" Q_DECL_EXPORT
int ritual_get_18QVideoFramePrivate11mappedCount(QVideoFramePrivate *self) {
  return self->mappedCount;
}

//  writes the data member int QVideoFramePrivate::mappedCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate11mappedCount(
    QVideoFramePrivate *self,
    int value) {
  self->mappedCount = value;
}

//  reads the data member QString QVideoFramePrivate::subtitleText
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QVideoFramePrivate12subtitleText(
    QVideoFramePrivate *self) {
  return new QString(self->subtitleText);
}

//  writes the data member QString QVideoFramePrivate::subtitleText
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate12subtitleText(
    QVideoFramePrivate *self,
    const QString *value) {
  self->subtitleText = *value;
}

//  reads the data member QImage QVideoFramePrivate::image
extern "C" Q_DECL_EXPORT
QImage *ritual_get_18QVideoFramePrivate5image(QVideoFramePrivate *self) {
  return &self->image;
}

//  writes the data member QImage QVideoFramePrivate::image
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate5image(
    QVideoFramePrivate *self,
    const QImage *value) {
  self->image = *value;
}

//  reads the data member VideoTransformation
//      QVideoFramePrivate::presentationTransformation
extern "C" Q_DECL_EXPORT
VideoTransformation *ritual_get_18QVideoFramePrivate26presentationTransformation(
    QVideoFramePrivate *self) {
  return &self->presentationTransformation;
}

//  writes the data member VideoTransformation
//      QVideoFramePrivate::presentationTransformation
extern "C" Q_DECL_EXPORT
void ritual_set_18QVideoFramePrivate26presentationTransformation(
    QVideoFramePrivate *self,
    const VideoTransformation *value) {
  self->presentationTransformation = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoFramePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoFramePrivate() {
  return new QMetaType(QMetaType::fromType<QVideoFramePrivate>());
}
