//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdatetime_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qdatetime_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QDateTime>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdatetime.h>
#include <QtCore/qcalendar.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlocale.h>
#include <QtCore/qset.h>
#include <QtCore/private/qcalendarmath_p.h>
#include <QtCore/private/qdatetime_p.h>
#ifdef Q_OS_DARWIN
#include <QtCore/private/qcore_mac_p.h>
#endif
#include <QtCore/private/qgregoriancalendar_p.h>
#include <QtCore/private/qlocale_tools_p.h>
#include <QtCore/private/qlocaltime_p.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/private/qstringconverter_p.h>
#include <QtCore/private/qstringiterator_p.h>
#if QT_CONFIG(timezone)
#endif
#if QT_CONFIG(datestring)
#  include <QtCore/private/qttemporalpattern_p.h>
#endif
#include <cmath>
#ifdef Q_OS_WIN
#  include <QtCore/qt_windows.h>
#endif
#include <QtCore/private/qtools_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/time/qdatetime.cpp, line 2759, as local:qdatetime.cpp:QDateTimeData
typedef QDateTimePrivate::QDateTimeData QDateTimeData;

//  from src/corelib/time/qdatetime.cpp, line 2818, as local:qdatetime.cpp:millisInSystemRange
static inline bool millisInSystemRange(qint64 millis, qint64 slack = 0)
{
    static const auto bounds = QLocalTime::computeSystemMillisRange();
    return (bounds.minClip || millis >= bounds.min - slack)
        && (bounds.maxClip || millis <= bounds.max + slack);
}

//  from src/corelib/time/qdatetime.cpp, line 2982, as local:qdatetime.cpp:toTransitionOptions
constexpr static QDateTimePrivate::TransitionOptions
toTransitionOptions(QDateTime::TransitionResolution res)
{
    switch (res) {
    case QDateTime::TransitionResolution::RelativeToBefore:
        return QDateTimePrivate::GapUseAfter | QDateTimePrivate::FoldUseBefore;
    case QDateTime::TransitionResolution::RelativeToAfter:
        return QDateTimePrivate::GapUseBefore | QDateTimePrivate::FoldUseAfter;
    case QDateTime::TransitionResolution::PreferBefore:
        return QDateTimePrivate::GapUseBefore | QDateTimePrivate::FoldUseBefore;
    case QDateTime::TransitionResolution::PreferAfter:
        return QDateTimePrivate::GapUseAfter | QDateTimePrivate::FoldUseAfter;
    case QDateTime::TransitionResolution::PreferStandard:
        return QDateTimePrivate::GapUseBefore
            | QDateTimePrivate::FoldUseAfter
            | QDateTimePrivate::FlipForReverseDst;
    case QDateTime::TransitionResolution::PreferDaylightSaving:
        return QDateTimePrivate::GapUseAfter
            | QDateTimePrivate::FoldUseBefore
            | QDateTimePrivate::FlipForReverseDst;
    case QDateTime::TransitionResolution::Reject: break;
    }
    return {};
}

//  from src/corelib/time/qdatetime.cpp, line 3135, as local:qdatetime.cpp:extractSpec
static constexpr inline Qt::TimeSpec extractSpec(QDateTimePrivate::StatusFlags status)
{
    return Qt::TimeSpec((status & QDateTimePrivate::TimeSpecMask).toInt() >> QDateTimePrivate::TimeSpecShift);
}

//  from src/corelib/time/qdatetime.cpp, line 3174, as local:qdatetime.cpp:getStatus
static inline QDateTimePrivate::StatusFlags getStatus(const QDateTimeData &d)
{
    if (d.isShort()) {
        // same as, but producing better code
        //return StatusFlag(d.data.status);
        return QDateTimePrivate::StatusFlag(qintptr(d.d) & 0xFF);
    }
    return d->m_status;
}

//  from src/corelib/time/qdatetime.cpp, line 3300, as local:qdatetime.cpp:refreshSimpleDateTime
static void refreshSimpleDateTime(QDateTimeData &d)
{
    auto status = getStatus(d);
    Q_ASSERT(QTimeZone::isUtcOrFixedOffset(extractSpec(status)));
    status.setFlag(QDateTimePrivate::ValidDateTime,
                   status.testFlags(QDateTimePrivate::ValidDate | QDateTimePrivate::ValidTime));

    if (status.testFlag(QDateTimePrivate::ShortData))
        d.data.status = status.toInt();
    else
        d->m_status = status;
}

//  from src/corelib/time/qdatetime.cpp, line 3527, as _ZN9QDateTime4DataD1Ev
inline QDateTime::Data::~Data()
{
    if (!isShort() && !d->ref.deref())
        delete d;
}

//  from src/corelib/time/qdatetime.cpp, line 3533, as _ZNK9QDateTime4Data7isShortEv
inline bool QDateTime::Data::isShort() const
{
    bool b = quintptr(d) & QDateTimePrivate::ShortData;

    // sanity check:
    Q_ASSERT(b || !d->m_status.testFlag(QDateTimePrivate::ShortData));

    // even if CanBeSmall = false, we have short data for a default-constructed
    // QDateTime object. But it's unlikely.
    if constexpr (CanBeSmall)
        return Q_LIKELY(b);
    return Q_UNLIKELY(b);
}
//  -----------------------------------------------------------------------

//  QDateTimePrivate::~QDateTimePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDateTimePrivateD1Ev(QDateTimePrivate *self) {
  delete self;
}

//  a QDateTime::Data a ritual of QDateTimePrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDateTimePrivate__QDateTime_Data(QDateTime::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qtimezone.h>

//  QDateTimePrivate::QDateTimePrivate()
extern "C" Q_DECL_EXPORT
QDateTimePrivate *ritual_ZN16QDateTimePrivateC1Ev() {
  return new QDateTimePrivate();
}

//  QDateTimePrivate::QDateTimePrivate(const QDateTimePrivate &other)
extern "C" Q_DECL_EXPORT
QDateTimePrivate *ritual_ZN16QDateTimePrivateC1ERKS_(
    const QDateTimePrivate *other) {
  return new QDateTimePrivate(*other);
}

//  reads the data member StatusFlags QDateTimePrivate::m_status
extern "C" Q_DECL_EXPORT
int ritual_get_16QDateTimePrivate8m_status(QDateTimePrivate *self) {
  return static_cast<int>(self->m_status.toInt());
}

//  writes the data member StatusFlags QDateTimePrivate::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate8m_status(
    QDateTimePrivate *self,
    int value) {
  self->m_status = QFlags<QDateTimePrivate::StatusFlag>::fromInt(value);
}

//  reads the data member qint64 QDateTimePrivate::m_msecs
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QDateTimePrivate7m_msecs(QDateTimePrivate *self) {
  return self->m_msecs;
}

//  writes the data member qint64 QDateTimePrivate::m_msecs
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate7m_msecs(
    QDateTimePrivate *self,
    qint64 value) {
  self->m_msecs = value;
}

//  reads the data member int QDateTimePrivate::m_offsetFromUtc
extern "C" Q_DECL_EXPORT
int ritual_get_16QDateTimePrivate15m_offsetFromUtc(QDateTimePrivate *self) {
  return self->m_offsetFromUtc;
}

//  writes the data member int QDateTimePrivate::m_offsetFromUtc
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate15m_offsetFromUtc(
    QDateTimePrivate *self,
    int value) {
  self->m_offsetFromUtc = value;
}

//  reads the data member QTimeZone QDateTimePrivate::m_timeZone
extern "C" Q_DECL_EXPORT
QTimeZone *ritual_get_16QDateTimePrivate10m_timeZone(
    QDateTimePrivate *self) {
  return &self->m_timeZone;
}

//  writes the data member QTimeZone QDateTimePrivate::m_timeZone
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate10m_timeZone(
    QDateTimePrivate *self,
    const QTimeZone *value) {
  self->m_timeZone = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDateTimePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDateTimePrivate() {
  return new QMetaType(QMetaType::fromType<QDateTimePrivate>());
}
