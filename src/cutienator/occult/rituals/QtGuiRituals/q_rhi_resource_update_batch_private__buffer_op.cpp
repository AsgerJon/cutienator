//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/rhi/qrhi.cpp, line 35, as _Z12QRHI_LOG_RUBv
inline const QLoggingCategory &QRHI_LOG_RUB()
{
    static const QLoggingCategory category("qt.rhi.rub");
    return category;
}
//  -----------------------------------------------------------------------

//  BufferOp
//      QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(QRhiBuffer
//      *buf, quint32 offset, quint32 size, const void *data)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp *ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp13dynamicUpdateEP10QRhiBufferjjPKv(
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    const void *data) {
  return new QRhiResourceUpdateBatchPrivate::BufferOp(
      QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(
          buf,
          offset,
          size,
          data));
}

//  void
//      QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(Buffe
//      rOp *op, QRhiBuffer *buf, quint32 offset, quint32 size, const void
//      *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp21changeToDynamicUpdateEPS0_P10QRhiBufferjjPKv(
    QRhiResourceUpdateBatchPrivate::BufferOp *op,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    const void *data) {
  QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(
      op,
      buf,
      offset,
      size,
      data);
}

//  BufferOp
//      QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(QRhiBuffer
//      *buf, quint32 offset, QByteArray data)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp *ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp13dynamicUpdateEP10QRhiBufferj10QByteArray(
    QRhiBuffer *buf,
    quint32 offset,
    const QByteArray *data) {
  return new QRhiResourceUpdateBatchPrivate::BufferOp(
      QRhiResourceUpdateBatchPrivate::BufferOp::dynamicUpdate(
          buf,
          offset,
          *data));
}

//  void
//      QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(Buffe
//      rOp *op, QRhiBuffer *buf, quint32 offset, QByteArray data)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp21changeToDynamicUpdateEPS0_P10QRhiBufferj10QByteArray(
    QRhiResourceUpdateBatchPrivate::BufferOp *op,
    QRhiBuffer *buf,
    quint32 offset,
    const QByteArray *data) {
  QRhiResourceUpdateBatchPrivate::BufferOp::changeToDynamicUpdate(
      op,
      buf,
      offset,
      *data);
}

//  BufferOp
//      QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(QRhiBuffer
//      *buf, quint32 offset, quint32 size, const void *data)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp *ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp12staticUploadEP10QRhiBufferjjPKv(
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    const void *data) {
  return new QRhiResourceUpdateBatchPrivate::BufferOp(
      QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(
          buf,
          offset,
          size,
          data));
}

//  void
//      QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(Buffer
//      Op *op, QRhiBuffer *buf, quint32 offset, quint32 size, const void
//      *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp20changeToStaticUploadEPS0_P10QRhiBufferjjPKv(
    QRhiResourceUpdateBatchPrivate::BufferOp *op,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    const void *data) {
  QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(
      op,
      buf,
      offset,
      size,
      data);
}

//  BufferOp
//      QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(QRhiBuffer
//      *buf, quint32 offset, QByteArray data)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp *ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp12staticUploadEP10QRhiBufferj10QByteArray(
    QRhiBuffer *buf,
    quint32 offset,
    const QByteArray *data) {
  return new QRhiResourceUpdateBatchPrivate::BufferOp(
      QRhiResourceUpdateBatchPrivate::BufferOp::staticUpload(
          buf,
          offset,
          *data));
}

//  void
//      QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(Buffer
//      Op *op, QRhiBuffer *buf, quint32 offset, QByteArray data)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp20changeToStaticUploadEPS0_P10QRhiBufferj10QByteArray(
    QRhiResourceUpdateBatchPrivate::BufferOp *op,
    QRhiBuffer *buf,
    quint32 offset,
    const QByteArray *data) {
  QRhiResourceUpdateBatchPrivate::BufferOp::changeToStaticUpload(
      op,
      buf,
      offset,
      *data);
}

//  BufferOp QRhiResourceUpdateBatchPrivate::BufferOp::read(QRhiBuffer *buf,
//      quint32 offset, quint32 size, QRhiReadbackResult *result)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp *ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOp4readEP10QRhiBufferjjP18QRhiReadbackResult(
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size,
    QRhiReadbackResult *result) {
  return new QRhiResourceUpdateBatchPrivate::BufferOp(
      QRhiResourceUpdateBatchPrivate::BufferOp::read(
          buf,
          offset,
          size,
          result));
}

//  QRhiResourceUpdateBatchPrivate::BufferOp::~BufferOp()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOpD1Ev(
    QRhiResourceUpdateBatchPrivate::BufferOp *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiResourceUpdateBatchPrivate::BufferOp::BufferOp()
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp *ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOpC1Ev() {
  return new QRhiResourceUpdateBatchPrivate::BufferOp();
}

//  QRhiResourceUpdateBatchPrivate::BufferOp::BufferOp(const
//      QRhiResourceUpdateBatchPrivate::BufferOp &other)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp *ritual_ZN30QRhiResourceUpdateBatchPrivate8BufferOpC1ERKS0_(
    const QRhiResourceUpdateBatchPrivate::BufferOp *other) {
  return new QRhiResourceUpdateBatchPrivate::BufferOp(*other);
}

//  reads the data member Type QRhiResourceUpdateBatchPrivate::BufferOp::type
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::BufferOp::Type ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp4type(
    QRhiResourceUpdateBatchPrivate::BufferOp *self) {
  return self->type;
}

//  writes the data member Type
//      QRhiResourceUpdateBatchPrivate::BufferOp::type
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp4type(
    QRhiResourceUpdateBatchPrivate::BufferOp *self,
    QRhiResourceUpdateBatchPrivate::BufferOp::Type value) {
  self->type = value;
}

//  reads the data member QRhiBuffer *
//      QRhiResourceUpdateBatchPrivate::BufferOp::buf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp3buf(
    QRhiResourceUpdateBatchPrivate::BufferOp *self) {
  return self->buf;
}

//  writes the data member QRhiBuffer *
//      QRhiResourceUpdateBatchPrivate::BufferOp::buf
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp3buf(
    QRhiResourceUpdateBatchPrivate::BufferOp *self,
    QRhiBuffer *value) {
  self->buf = value;
}

//  reads the data member quint32
//      QRhiResourceUpdateBatchPrivate::BufferOp::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp6offset(
    QRhiResourceUpdateBatchPrivate::BufferOp *self) {
  return self->offset;
}

//  writes the data member quint32
//      QRhiResourceUpdateBatchPrivate::BufferOp::offset
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp6offset(
    QRhiResourceUpdateBatchPrivate::BufferOp *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member QRhiBufferData
//      QRhiResourceUpdateBatchPrivate::BufferOp::data
extern "C" Q_DECL_EXPORT
QRhiBufferData *ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp4data(
    QRhiResourceUpdateBatchPrivate::BufferOp *self) {
  return &self->data;
}

//  writes the data member QRhiBufferData
//      QRhiResourceUpdateBatchPrivate::BufferOp::data
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp4data(
    QRhiResourceUpdateBatchPrivate::BufferOp *self,
    const QRhiBufferData *value) {
  self->data = *value;
}

//  reads the data member quint32
//      QRhiResourceUpdateBatchPrivate::BufferOp::readSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp8readSize(
    QRhiResourceUpdateBatchPrivate::BufferOp *self) {
  return self->readSize;
}

//  writes the data member quint32
//      QRhiResourceUpdateBatchPrivate::BufferOp::readSize
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp8readSize(
    QRhiResourceUpdateBatchPrivate::BufferOp *self,
    quint32 value) {
  self->readSize = value;
}

//  reads the data member QRhiReadbackResult *
//      QRhiResourceUpdateBatchPrivate::BufferOp::result
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_get_30QRhiResourceUpdateBatchPrivate8BufferOp6result(
    QRhiResourceUpdateBatchPrivate::BufferOp *self) {
  return self->result;
}

//  writes the data member QRhiReadbackResult *
//      QRhiResourceUpdateBatchPrivate::BufferOp::result
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate8BufferOp6result(
    QRhiResourceUpdateBatchPrivate::BufferOp *self,
    QRhiReadbackResult *value) {
  self->result = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiResourceUpdateBatchPrivate::BufferOp, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiResourceUpdateBatchPrivate_BufferOp() {
  return new QMetaType(QMetaType::fromType<QRhiResourceUpdateBatchPrivate::BufferOp>());
}
