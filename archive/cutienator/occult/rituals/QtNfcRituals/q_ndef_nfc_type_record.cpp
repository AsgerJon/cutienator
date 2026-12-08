//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/6.12.0/QtNfc/private/qndefnfcsmartposterrecord_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNfc/private/qtnfcglobal_p.h>
#include <QtNfc/QtNfc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/private/qndefnfcsmartposterrecord_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/qndefrecord.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/qndefnfcsmartposterrecord.h>
#include <QtNfc/private/qndefnfcsmartposterrecord_p.h>
#include <QtNfc/qndefmessage.h>
#include <QtCore/QString>
#include <QtCore/QStringList>
#include <QtCore/QUrl>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/nfc/qndefnfcsmartposterrecord.cpp, line 782, as _ZN18QNdefNfcTypeRecord11setTypeInfoERK7QString
inline void QNdefNfcTypeRecord::setTypeInfo(const QString &type)
{
    setPayload(type.toUtf8());
}

//  from ../qtconnectivity/src/nfc/qndefnfcsmartposterrecord.cpp, line 787, as _ZNK18QNdefNfcTypeRecord8typeInfoEv
inline QString QNdefNfcTypeRecord::typeInfo() const
{
    return QString::fromUtf8(payload());
}
//  -----------------------------------------------------------------------

//  QNdefNfcTypeRecord::QNdefNfcTypeRecord()
extern "C" Q_DECL_EXPORT
QNdefNfcTypeRecord *ritual_ZN18QNdefNfcTypeRecordC1Ev() {
  return new QNdefNfcTypeRecord();
}

//  QNdefNfcTypeRecord::QNdefNfcTypeRecord(const QNdefRecord &other)
extern "C" Q_DECL_EXPORT
QNdefNfcTypeRecord *ritual_ZN18QNdefNfcTypeRecordC1ERK11QNdefRecord(
    const QNdefRecord *other) {
  return new QNdefNfcTypeRecord(*other);
}

//  void QNdefNfcTypeRecord::setTypeInfo(const QString &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QNdefNfcTypeRecord11setTypeInfoERK7QString(
    QNdefNfcTypeRecord *self,
    const QString *type) {
  self->setTypeInfo(*type);
}

//  QString QNdefNfcTypeRecord::typeInfo() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QNdefNfcTypeRecord8typeInfoEv(
    const QNdefNfcTypeRecord *self) {
  return new QString(self->typeInfo());
}

//  QNdefNfcTypeRecord::~QNdefNfcTypeRecord()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QNdefNfcTypeRecordD1Ev(QNdefNfcTypeRecord *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QNdefNfcTypeRecord::QNdefNfcTypeRecord(const QNdefNfcTypeRecord &other)
extern "C" Q_DECL_EXPORT
QNdefNfcTypeRecord *ritual_ZN18QNdefNfcTypeRecordC1ERKS_(
    const QNdefNfcTypeRecord *other) {
  return new QNdefNfcTypeRecord(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNdefNfcTypeRecord, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNdefNfcTypeRecord() {
  return new QMetaType(QMetaType::fromType<QNdefNfcTypeRecord>());
}
