//  Written by dev_tooling.RitualGenerator from the records of
//  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverrequestfilter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHttpServer/QtHttpServer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverrequestfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHttpServer/private/qhttpserverrequestfilter_p.h>
#include <QtCore/qdatetime.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qthttpserver/src/httpserver/qhttpserverrequestfilter.cpp, line 146, as _ZNK24QHttpServerRequestFilter6IpInfo9isGarbageEx
inline bool QHttpServerRequestFilter::IpInfo::isGarbage(qint64 currTime) const
{
    // ip info is garbage if we got no requests during next period
    return (currTime >= m_thisPeriodEnd + QHttpServerRequestFilterPrivate::cPeriodDurationMSec);
}
//  -----------------------------------------------------------------------

//  QHttpServerRequestFilter::IpInfo::IpInfo()
extern "C" Q_DECL_EXPORT
QHttpServerRequestFilter::IpInfo *ritual_ZN24QHttpServerRequestFilter6IpInfoC1Ev() {
  return new QHttpServerRequestFilter::IpInfo();
}

//  QHttpServerRequestFilter::IpInfo::IpInfo(qint64 thisPeriodEnd)
extern "C" Q_DECL_EXPORT
QHttpServerRequestFilter::IpInfo *ritual_ZN24QHttpServerRequestFilter6IpInfoC1Ex(
    qint64 thisPeriodEnd) {
  return new QHttpServerRequestFilter::IpInfo(thisPeriodEnd);
}

//  bool QHttpServerRequestFilter::IpInfo::isGarbage(qint64 currTime) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QHttpServerRequestFilter6IpInfo9isGarbageEx(
    const QHttpServerRequestFilter::IpInfo *self,
    qint64 currTime) {
  return self->isGarbage(currTime);
}

//  reads the data member qint64
//      QHttpServerRequestFilter::IpInfo::m_thisPeriodEnd
extern "C" Q_DECL_EXPORT
qint64 ritual_get_24QHttpServerRequestFilter6IpInfo15m_thisPeriodEnd(
    QHttpServerRequestFilter::IpInfo *self) {
  return self->m_thisPeriodEnd;
}

//  writes the data member qint64
//      QHttpServerRequestFilter::IpInfo::m_thisPeriodEnd
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpServerRequestFilter6IpInfo15m_thisPeriodEnd(
    QHttpServerRequestFilter::IpInfo *self,
    qint64 value) {
  self->m_thisPeriodEnd = value;
}

//  reads the data member unsigned int
//      QHttpServerRequestFilter::IpInfo::m_nRequests
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_24QHttpServerRequestFilter6IpInfo11m_nRequests(
    QHttpServerRequestFilter::IpInfo *self) {
  return self->m_nRequests;
}

//  writes the data member unsigned int
//      QHttpServerRequestFilter::IpInfo::m_nRequests
extern "C" Q_DECL_EXPORT
void ritual_set_24QHttpServerRequestFilter6IpInfo11m_nRequests(
    QHttpServerRequestFilter::IpInfo *self,
    unsigned int value) {
  self->m_nRequests = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHttpServerRequestFilter::IpInfo::~IpInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QHttpServerRequestFilter6IpInfoD1Ev(
    QHttpServerRequestFilter::IpInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHttpServerRequestFilter::IpInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpServerRequestFilter_IpInfo() {
  return new QMetaType(QMetaType::fromType<QHttpServerRequestFilter::IpInfo>());
}
