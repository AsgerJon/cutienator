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

//  QRhiBufferData::QRhiBufferData()
extern "C" Q_DECL_EXPORT
QRhiBufferData *ritual_ZN14QRhiBufferDataC1Ev() {
  return new QRhiBufferData();
}

//  QRhiBufferData::~QRhiBufferData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QRhiBufferDataD1Ev(QRhiBufferData *self) {
  delete self;
}

//  QRhiBufferData::QRhiBufferData(const QRhiBufferData &other)
extern "C" Q_DECL_EXPORT
QRhiBufferData *ritual_ZN14QRhiBufferDataC1ERKS_(
    const QRhiBufferData *other) {
  return new QRhiBufferData(*other);
}

//  QRhiBufferData &QRhiBufferData::operator=(const QRhiBufferData &other)
extern "C" Q_DECL_EXPORT
QRhiBufferData *ritual_ZN14QRhiBufferDataaSERKS_(
    QRhiBufferData *self,
    const QRhiBufferData *other) {
  return &(self->operator=(*other));
}

//  const char *QRhiBufferData::constData() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK14QRhiBufferData9constDataEv(
    const QRhiBufferData *self) {
  return self->constData();
}

//  quint32 QRhiBufferData::size() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK14QRhiBufferData4sizeEv(const QRhiBufferData *self) {
  return self->size();
}

//  quint32 QRhiBufferData::largeAlloc() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK14QRhiBufferData10largeAllocEv(
    const QRhiBufferData *self) {
  return self->largeAlloc();
}

//  void QRhiBufferData::assign(const char *s, quint32 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QRhiBufferData6assignEPKcj(
    QRhiBufferData *self,
    const char *s,
    quint32 size) {
  self->assign(s, size);
}

//  void QRhiBufferData::assign(QByteArray data)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QRhiBufferData6assignE10QByteArray(
    QRhiBufferData *self,
    const QByteArray *data) {
  self->assign(*data);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRhiBufferDataPrivate * QRhiBufferData::d
extern "C" Q_DECL_EXPORT
QRhiBufferDataPrivate *ritual_get_14QRhiBufferData1d(QRhiBufferData *self) {
  return self->d;
}

//  writes the data member QRhiBufferDataPrivate * QRhiBufferData::d
extern "C" Q_DECL_EXPORT
void ritual_set_14QRhiBufferData1d(
    QRhiBufferData *self,
    QRhiBufferDataPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiBufferData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiBufferData() {
  return new QMetaType(QMetaType::fromType<QRhiBufferData>());
}
