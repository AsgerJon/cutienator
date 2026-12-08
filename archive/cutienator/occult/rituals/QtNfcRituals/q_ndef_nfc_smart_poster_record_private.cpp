//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/6.12.0/QtNfc/private/qndefnfcsmartposterrecord_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNfc/private/qtnfcglobal_p.h>
#include <QtNfc/QtNfc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/private/qndefnfcsmartposterrecord_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  from ../qtconnectivity/src/nfc/qndefnfcsmartposterrecord.cpp, line 62, as _ZN32QNdefNfcSmartPosterRecordPrivateD1Ev
inline QNdefNfcSmartPosterRecordPrivate::~QNdefNfcSmartPosterRecordPrivate()
{
    cleanup();
}

//  from ../qtconnectivity/src/nfc/qndefnfcsmartposterrecord.cpp, line 67, as _ZN32QNdefNfcSmartPosterRecordPrivate7cleanupEv
inline void QNdefNfcSmartPosterRecordPrivate::cleanup()
{
    // Clean-up existing internal structure
    m_titleList.clear();
    delete m_uri;
    delete m_action;
    m_iconList.clear();
    delete m_size;
    delete m_type;
}
//  -----------------------------------------------------------------------

//  QNdefNfcSmartPosterRecordPrivate::QNdefNfcSmartPosterRecordPrivate()
extern "C" Q_DECL_EXPORT
QNdefNfcSmartPosterRecordPrivate *ritual_ZN32QNdefNfcSmartPosterRecordPrivateC1Ev() {
  return new QNdefNfcSmartPosterRecordPrivate();
}

//  QNdefNfcSmartPosterRecordPrivate::~QNdefNfcSmartPosterRecordPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QNdefNfcSmartPosterRecordPrivateD1Ev(
    QNdefNfcSmartPosterRecordPrivate *self) {
  delete self;
}

//  void QNdefNfcSmartPosterRecordPrivate::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QNdefNfcSmartPosterRecordPrivate7cleanupEv(
    QNdefNfcSmartPosterRecordPrivate *self) {
  self->cleanup();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNfc/qndefnfctextrecord.h>
#include <QtCore/qlist.h>

//  QNdefNfcSmartPosterRecordPrivate::QNdefNfcSmartPosterRecordPrivate(const
//      QNdefNfcSmartPosterRecordPrivate &other)
extern "C" Q_DECL_EXPORT
QNdefNfcSmartPosterRecordPrivate *ritual_ZN32QNdefNfcSmartPosterRecordPrivateC1ERKS_(
    const QNdefNfcSmartPosterRecordPrivate *other) {
  return new QNdefNfcSmartPosterRecordPrivate(*other);
}

//  reads the data member QList<QNdefNfcTextRecord>
//      QNdefNfcSmartPosterRecordPrivate::m_titleList
extern "C" Q_DECL_EXPORT
QList<QNdefNfcTextRecord> *ritual_get_32QNdefNfcSmartPosterRecordPrivate11m_titleList(
    QNdefNfcSmartPosterRecordPrivate *self) {
  return &self->m_titleList;
}

//  writes the data member QList<QNdefNfcTextRecord>
//      QNdefNfcSmartPosterRecordPrivate::m_titleList
extern "C" Q_DECL_EXPORT
void ritual_set_32QNdefNfcSmartPosterRecordPrivate11m_titleList(
    QNdefNfcSmartPosterRecordPrivate *self,
    const QList<QNdefNfcTextRecord> *value) {
  self->m_titleList = *value;
}

//  reads the data member QNdefNfcUriRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_uri
extern "C" Q_DECL_EXPORT
QNdefNfcUriRecord *ritual_get_32QNdefNfcSmartPosterRecordPrivate5m_uri(
    QNdefNfcSmartPosterRecordPrivate *self) {
  return self->m_uri;
}

//  writes the data member QNdefNfcUriRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_uri
extern "C" Q_DECL_EXPORT
void ritual_set_32QNdefNfcSmartPosterRecordPrivate5m_uri(
    QNdefNfcSmartPosterRecordPrivate *self,
    QNdefNfcUriRecord *value) {
  self->m_uri = value;
}

//  reads the data member QNdefNfcActRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_action
extern "C" Q_DECL_EXPORT
QNdefNfcActRecord *ritual_get_32QNdefNfcSmartPosterRecordPrivate8m_action(
    QNdefNfcSmartPosterRecordPrivate *self) {
  return self->m_action;
}

//  writes the data member QNdefNfcActRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_32QNdefNfcSmartPosterRecordPrivate8m_action(
    QNdefNfcSmartPosterRecordPrivate *self,
    QNdefNfcActRecord *value) {
  self->m_action = value;
}

//  reads the data member QList<QNdefNfcIconRecord>
//      QNdefNfcSmartPosterRecordPrivate::m_iconList
extern "C" Q_DECL_EXPORT
QList<QNdefNfcIconRecord> *ritual_get_32QNdefNfcSmartPosterRecordPrivate10m_iconList(
    QNdefNfcSmartPosterRecordPrivate *self) {
  return &self->m_iconList;
}

//  writes the data member QList<QNdefNfcIconRecord>
//      QNdefNfcSmartPosterRecordPrivate::m_iconList
extern "C" Q_DECL_EXPORT
void ritual_set_32QNdefNfcSmartPosterRecordPrivate10m_iconList(
    QNdefNfcSmartPosterRecordPrivate *self,
    const QList<QNdefNfcIconRecord> *value) {
  self->m_iconList = *value;
}

//  reads the data member QNdefNfcSizeRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_size
extern "C" Q_DECL_EXPORT
QNdefNfcSizeRecord *ritual_get_32QNdefNfcSmartPosterRecordPrivate6m_size(
    QNdefNfcSmartPosterRecordPrivate *self) {
  return self->m_size;
}

//  writes the data member QNdefNfcSizeRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_32QNdefNfcSmartPosterRecordPrivate6m_size(
    QNdefNfcSmartPosterRecordPrivate *self,
    QNdefNfcSizeRecord *value) {
  self->m_size = value;
}

//  reads the data member QNdefNfcTypeRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_type
extern "C" Q_DECL_EXPORT
QNdefNfcTypeRecord *ritual_get_32QNdefNfcSmartPosterRecordPrivate6m_type(
    QNdefNfcSmartPosterRecordPrivate *self) {
  return self->m_type;
}

//  writes the data member QNdefNfcTypeRecord *
//      QNdefNfcSmartPosterRecordPrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_32QNdefNfcSmartPosterRecordPrivate6m_type(
    QNdefNfcSmartPosterRecordPrivate *self,
    QNdefNfcTypeRecord *value) {
  self->m_type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNdefNfcSmartPosterRecordPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNdefNfcSmartPosterRecordPrivate() {
  return new QMetaType(QMetaType::fromType<QNdefNfcSmartPosterRecordPrivate>());
}
