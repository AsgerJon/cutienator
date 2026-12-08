//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qdatetime.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qtimezone.h>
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

//  from src/corelib/time/qdatetime.cpp, line 2758, as local:qdatetime.cpp:ShortData
typedef QDateTimePrivate::QDateTimeShortData ShortData;

//  from src/corelib/time/qdatetime.cpp, line 2759, as local:qdatetime.cpp:QDateTimeData
typedef QDateTimePrivate::QDateTimeData QDateTimeData;

//  from src/corelib/time/qdatetime.cpp, line 3112, as local:qdatetime.cpp:specCanBeSmall
static inline bool specCanBeSmall(Qt::TimeSpec spec)
{
    return spec == Qt::LocalTime || spec == Qt::UTC;
}

//  from src/corelib/time/qdatetime.cpp, line 3117, as local:qdatetime.cpp:msecsCanBeSmall
static inline bool msecsCanBeSmall(qint64 msecs)
{
    if constexpr (!QDateTimeData::CanBeSmall)
        return false;

    ShortData sd;
    sd.msecs = qintptr(msecs);
    return sd.msecs == msecs;
}

//  from src/corelib/time/qdatetime.cpp, line 3127, as local:qdatetime.cpp:mergeSpec
static constexpr inline
QDateTimePrivate::StatusFlags mergeSpec(QDateTimePrivate::StatusFlags status, Qt::TimeSpec spec)
{
    status &= ~QDateTimePrivate::TimeSpecMask;
    status |= QDateTimePrivate::StatusFlags::fromInt(int(spec) << QDateTimePrivate::TimeSpecShift);
    return status;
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

//  from src/corelib/time/qdatetime.cpp, line 3184, as local:qdatetime.cpp:getSpec
static inline Qt::TimeSpec getSpec(const QDateTimeData &d)
{
    return extractSpec(getStatus(d));
}

//  from src/corelib/time/qdatetime.cpp, line 3447, as _ZN9QDateTime4DataC1Ev
inline QDateTime::Data::Data() noexcept
{
    // default-constructed data has a special exception:
    // it can be small even if CanBeSmall == false
    // (optimization so we don't allocate memory in the default constructor)
    quintptr value = mergeSpec(QDateTimePrivate::ShortData, Qt::LocalTime).toInt();
    d = reinterpret_cast<QDateTimePrivate *>(value);
}

//  from src/corelib/time/qdatetime.cpp, line 3456, as _ZN9QDateTime4DataC1ERK9QTimeZone
inline QDateTime::Data::Data(const QTimeZone &zone)
{
    Qt::TimeSpec spec = zone.timeSpec();
    if (CanBeSmall && Q_LIKELY(specCanBeSmall(spec))) {
        quintptr value = mergeSpec(QDateTimePrivate::ShortData, spec).toInt();
        d = reinterpret_cast<QDateTimePrivate *>(value);
        Q_ASSERT(isShort());
    } else {
        // the structure is too small, we need to detach
        d = new QDateTimePrivate;
        d->ref.ref();
        d->m_status = mergeSpec({}, spec);
        if (spec == Qt::OffsetFromUTC)
            d->m_offsetFromUtc = zone.fixedSecondsAheadOfUtc();
        else if (spec == Qt::TimeZone)
            d->m_timeZone = zone;
        Q_ASSERT(!isShort());
    }
}

//  from src/corelib/time/qdatetime.cpp, line 3476, as _ZN9QDateTime4DataC1ERKS0_
inline QDateTime::Data::Data(const Data &other) noexcept
    : data(other.data)
{
    if (!isShort()) {
        // check if we could shrink
        if (specCanBeSmall(extractSpec(d->m_status)) && msecsCanBeSmall(d->m_msecs)) {
            ShortData sd;
            sd.msecs = qintptr(d->m_msecs);
            sd.status = (d->m_status | QDateTimePrivate::ShortData).toInt();
            data = sd;
        } else {
            // no, have to keep it big
            d->ref.ref();
        }
    }
}

//  from src/corelib/time/qdatetime.cpp, line 3493, as _ZN9QDateTime4DataC1EOS0_
inline QDateTime::Data::Data(Data &&other) noexcept
    : data(other.data)
{
    // reset the other to a short state
    Data dummy;
    Q_ASSERT(dummy.isShort());
    other.data = dummy.data;
}

//  from src/corelib/time/qdatetime.cpp, line 3502, as _ZN9QDateTime4DataaSERKS0_
inline QDateTime::Data &QDateTime::Data::operator=(const Data &other) noexcept
{
    if (isShort() ? data == other.data : d == other.d)
        return *this;

    auto x = d;
    d = other.d;
    if (!other.isShort()) {
        // check if we could shrink
        if (specCanBeSmall(extractSpec(other.d->m_status)) && msecsCanBeSmall(other.d->m_msecs)) {
            ShortData sd;
            sd.msecs = qintptr(other.d->m_msecs);
            sd.status = (other.d->m_status | QDateTimePrivate::ShortData).toInt();
            data = sd;
        } else {
            // no, have to keep it big
            other.d->ref.ref();
        }
    }

    if (!(quintptr(x) & QDateTimePrivate::ShortData) && !x->ref.deref())
        delete x;
    return *this;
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

//  from src/corelib/time/qdatetime.cpp, line 3569, as _ZN9QDateTime4Data10invalidateEv
inline void QDateTime::Data::invalidate()
{
    if (isShort()) {
        data.status &= ~int(QDateTimePrivate::ValidityMask);
    } else {
        detach();
        d->m_status &= ~QDateTimePrivate::ValidityMask;
    }
}

//  from src/corelib/time/qdatetime.cpp, line 3547, as _ZN9QDateTime4Data6detachEv
inline void QDateTime::Data::detach()
{
    QDateTimePrivate *x;
    bool wasShort = isShort();
    if (wasShort) {
        // force enlarging
        x = new QDateTimePrivate;
        x->m_status = QDateTimePrivate::StatusFlags::fromInt(data.status) & ~QDateTimePrivate::ShortData;
        x->m_msecs = data.msecs;
    } else {
        if (d->ref.loadRelaxed() == 1)
            return;

        x = new QDateTimePrivate(*d);
    }

    x->ref.storeRelaxed(1);
    if (!wasShort && !d->ref.deref())
        delete d;
    d = x;
}

//  from src/corelib/time/qdatetime.cpp, line 3598, as _ZNK9QDateTime4DataptEv
inline const QDateTimePrivate *QDateTime::Data::operator->() const
{
    Q_ASSERT(!isShort());
    return d;
}

//  from src/corelib/time/qdatetime.cpp, line 3604, as _ZN9QDateTime4DataptEv
inline QDateTimePrivate *QDateTime::Data::operator->()
{
    // should we attempt to detach here?
    Q_ASSERT(!isShort());
    Q_ASSERT(d->ref.loadRelaxed() == 1);
    return d;
}
//  -----------------------------------------------------------------------

//  QDateTime::Data::Data()
extern "C" Q_DECL_EXPORT
QDateTime::Data *ritual_ZN9QDateTime4DataC1Ev() {
  return new QDateTime::Data();
}

//  QDateTime::Data::Data(const QTimeZone &a0)
extern "C" Q_DECL_EXPORT
QDateTime::Data *ritual_ZN9QDateTime4DataC1ERK9QTimeZone(
    const QTimeZone *a0) {
  return new QDateTime::Data(*a0);
}

//  QDateTime::Data::Data(const Data &other)
extern "C" Q_DECL_EXPORT
QDateTime::Data *ritual_ZN9QDateTime4DataC1ERKS0_(
    const QDateTime::Data *other) {
  return new QDateTime::Data(*other);
}

//  QDateTime::Data::Data(Data &&other)
extern "C" Q_DECL_EXPORT
QDateTime::Data *ritual_ZN9QDateTime4DataC1EOS0_(QDateTime::Data *other) {
  return new QDateTime::Data(std::move(*other));
}

//  Data &QDateTime::Data::operator=(const Data &other)
extern "C" Q_DECL_EXPORT
QDateTime::Data *ritual_ZN9QDateTime4DataaSERKS0_(
    QDateTime::Data *self,
    const QDateTime::Data *other) {
  return &(self->operator=(*other));
}

//  Data &QDateTime::Data::operator=(Data &&other)
extern "C" Q_DECL_EXPORT
QDateTime::Data *ritual_ZN9QDateTime4DataaSEOS0_(
    QDateTime::Data *self,
    QDateTime::Data *other) {
  return &(self->operator=(std::move(*other)));
}

//  QDateTime::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QDateTime4DataD1Ev(QDateTime::Data *self) {
  delete self;
}

//  void QDateTime::Data::swap(Data &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QDateTime4Data4swapERS0_(
    QDateTime::Data *self,
    QDateTime::Data *other) {
  self->swap(*other);
}

//  bool QDateTime::Data::isShort() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QDateTime4Data7isShortEv(const QDateTime::Data *self) {
  return self->isShort();
}

//  void QDateTime::Data::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QDateTime4Data10invalidateEv(QDateTime::Data *self) {
  self->invalidate();
}

//  void QDateTime::Data::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QDateTime4Data6detachEv(QDateTime::Data *self) {
  self->detach();
}

//  const QDateTimePrivate *QDateTime::Data::operator->() const
extern "C" Q_DECL_EXPORT
const QDateTimePrivate *ritual_ZNK9QDateTime4DataptEv(
    const QDateTime::Data *self) {
  return self->operator->();
}

//  QDateTimePrivate *QDateTime::Data::operator->()
extern "C" Q_DECL_EXPORT
QDateTimePrivate *ritual_ZN9QDateTime4DataptEv(QDateTime::Data *self) {
  return self->operator->();
}

//  reads the data member QDateTimePrivate * QDateTime::Data::d
extern "C" Q_DECL_EXPORT
QDateTimePrivate *ritual_get_9QDateTime4Data1d(QDateTime::Data *self) {
  return self->d;
}

//  writes the data member QDateTimePrivate * QDateTime::Data::d
extern "C" Q_DECL_EXPORT
void ritual_set_9QDateTime4Data1d(
    QDateTime::Data *self,
    QDateTimePrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member ShortData QDateTime::Data::data
extern "C" Q_DECL_EXPORT
QDateTime::ShortData *ritual_get_9QDateTime4Data4data(
    QDateTime::Data *self) {
  return &self->data;
}

//  writes the data member ShortData QDateTime::Data::data
extern "C" Q_DECL_EXPORT
void ritual_set_9QDateTime4Data4data(
    QDateTime::Data *self,
    const QDateTime::ShortData *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDateTime::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDateTime_Data() {
  return new QMetaType(QMetaType::fromType<QDateTime::Data>());
}
