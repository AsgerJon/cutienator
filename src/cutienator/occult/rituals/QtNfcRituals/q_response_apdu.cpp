//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/6.12.0/QtNfc/private/qapduutils_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: completed by hand: status(). Edited by hand on 2026-11-30
//  (the hand fix): the rituals the cute class calls that this file lacked
//  are added at its end, under the heading of that day: written by
//  dev_tooling.RitualGenerator, with its probe compiled as the summon
//  compiles the file, which its probe of every part at once refused. Kept as
//  it is when the generator runs again.
#include <QtNfc/private/qtnfcglobal_p.h>
#include <QtNfc/QtNfc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/private/qapduutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "qapduutils_p.h"
#include <QtCore/QtEndian>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/nfc/qapduutils.cpp, line 25, as _ZN13QResponseApduC1ERK10QByteArray
inline QResponseApdu::QResponseApdu(const QByteArray &response)
{
    const auto view = qToByteArrayViewIgnoringNull(response);
    if (view.size() < 2) {
        m_status = Empty;
        m_data = response;
    } else {
        const auto dataSize = view.size() - 2;
        m_status = qFromBigEndian(qFromUnaligned<uint16_t>(view.data() + dataSize));
        m_data = response.left(dataSize);
    }
}
//  -----------------------------------------------------------------------

//  QResponseApdu::QResponseApdu(const QByteArray &response)
extern "C" Q_DECL_EXPORT
QResponseApdu *ritual_ZN13QResponseApduC1ERK10QByteArray(
    const QByteArray *response) {
  return new QResponseApdu(*response);
}

//  const QByteArray &QResponseApdu::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13QResponseApdu4dataEv(const QResponseApdu *self) {
  return new QByteArray(self->data());
}

//  bool QResponseApdu::isOk() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QResponseApdu4isOkEv(const QResponseApdu *self) {
  return self->isOk();
}

//  QResponseApdu::~QResponseApdu()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QResponseApduD1Ev(QResponseApdu *self) {
  delete self;
}

//  uint16_t QResponseApdu::status() const
extern "C" Q_DECL_EXPORT
unsigned short ritual_ZNK13QResponseApdu6statusEv(const QResponseApdu *self) {
  return self->status();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

//  Edited by hand on 2026-11-30: the list of switches the line below
//  asks, which no header pulled in before it names.
#include <QtNfc/qtnfc-config.h>
#if QT_CONFIG(pcsclite)

//  QResponseApdu::QResponseApdu(const QResponseApdu &other)
extern "C" Q_DECL_EXPORT
QResponseApdu *ritual_ZN13QResponseApduC1ERKS_(const QResponseApdu *other) {
  return new QResponseApdu(*other);
}

//  reads the data member QByteArray QResponseApdu::m_data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QResponseApdu6m_data(QResponseApdu *self) {
  return &self->m_data;
}

//  writes the data member QByteArray QResponseApdu::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_13QResponseApdu6m_data(
    QResponseApdu *self,
    const QByteArray *value) {
  self->m_data = *value;
}

//  reads the data member uint16_t QResponseApdu::m_status
extern "C" Q_DECL_EXPORT
uint16_t ritual_get_13QResponseApdu8m_status(QResponseApdu *self) {
  return self->m_status;
}

//  writes the data member uint16_t QResponseApdu::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_13QResponseApdu8m_status(
    QResponseApdu *self,
    uint16_t value) {
  self->m_status = value;
}

#endif  // QT_CONFIG(pcsclite)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(pcsclite)

//  the QMetaType of QResponseApdu, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QResponseApdu() {
  return new QMetaType(QMetaType::fromType<QResponseApdu>());
}

#endif  // QT_CONFIG(pcsclite)
