//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4dateobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4dateobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdatetime.h>
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4dateobject_p.h>
#include <QtQml/private/qv4runtime_p.h>
#include <QtQml/private/qv4symbol_p.h>
#include <QtCore/QDebug>
#include <QtCore/QDateTime>
#include <QtCore/private/qlocaltime_p.h>
#include <QtCore/QStringList>
#include <QtCore/QTimeZone>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 20, as local:qv4dateobject.cpp:MinutesPerHour
static const double MinutesPerHour = 60.0;

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 21, as local:qv4dateobject.cpp:SecondsPerMinute
static const double SecondsPerMinute = 60.0;

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 22, as local:qv4dateobject.cpp:msPerSecond
static const double msPerSecond = 1000.0;

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 25, as local:qv4dateobject.cpp:msPerDay
static const double msPerDay = 86400000.0;

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 76, as local:qv4dateobject.cpp:DayFromYear
static inline double DayFromYear(double y)
{
    return 365 * (y - 1970)
        + ::floor((y - 1969) / 4)
        - ::floor((y - 1901) / 100)
        + ::floor((y - 1601) / 400);
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 188, as local:qv4dateobject.cpp:MakeTime
static inline double MakeTime(double hour, double min, double sec, double ms)
{
    if (!qIsFinite(hour) || !qIsFinite(min) || !qIsFinite(sec) || !qIsFinite(ms))
        return qQNaN();
    hour = QV4::Value::toInteger(hour);
    min = QV4::Value::toInteger(min);
    sec = QV4::Value::toInteger(sec);
    ms = QV4::Value::toInteger(ms);
    return ((hour * MinutesPerHour + min) * SecondsPerMinute + sec) * msPerSecond + ms;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 199, as local:qv4dateobject.cpp:DayFromMonth
static inline double DayFromMonth(double month, double leap)
{
    switch ((int) month) {
    case 0: return 0;
    case 1: return 31.0;
    case 2: return 59.0 + leap;
    case 3: return 90.0 + leap;
    case 4: return 120.0 + leap;
    case 5: return 151.0 + leap;
    case 6: return 181.0 + leap;
    case 7: return 212.0 + leap;
    case 8: return 243.0 + leap;
    case 9: return 273.0 + leap;
    case 10: return 304.0 + leap;
    case 11: return 334.0 + leap;
    }

    return qt_qnan(); // ### assert?
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 279, as local:qv4dateobject.cpp:DaylightSavingTA
static inline double DaylightSavingTA(double t, double localTZA) // t is a UTC time
{
    return QLocalTime::getUtcOffset(qint64(t)) * 1e3 - localTZA;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 293, as local:qv4dateobject.cpp:UTC
static inline double UTC(double t, double localTZA)
{
    // Flawed, yet verbatim from the spec:
    return t - localTZA - DaylightSavingTA(t - localTZA, localTZA);
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 555, as local:qv4dateobject.cpp:ToDateTime
static inline QDateTime ToDateTime(double t, QTimeZone zone)
{
    if (std::isnan(t))
        return QDateTime().toTimeZone(zone);
    return QDateTime::fromMSecsSinceEpoch(t, zone);
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 639, as _ZN3QV44Date4initEd
namespace QV4 {
inline void Date::init(double value)
{
    storage = encode(value);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 644, as _ZN3QV44Date4initERK9QDateTime
namespace QV4 {
inline void Date::init(const QDateTime &when)
{
    storage = encode(when) | HasQDate | HasQTime;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 649, as _ZN3QV44Date4initE5QDate
namespace QV4 {
inline void Date::init(QDate date)
{
    storage = encode(date.startOfDay(QTimeZone::UTC)) | HasQDate;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 680, as _ZNK3QV44Date7toQDateEv
namespace QV4 {
inline QDate Date::toQDate() const
{
    return toQDateTime().date();
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 685, as _ZNK3QV44Date7toQTimeEv
namespace QV4 {
inline QTime Date::toQTime() const
{
    return toQDateTime().time();
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 690, as _ZNK3QV44Date11toQDateTimeEv
namespace QV4 {
inline QDateTime Date::toQDateTime() const
{
    return ToDateTime(operator double(), QTimeZone::LocalTime);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 695, as _ZNK3QV44Date9toVariantEv
namespace QV4 {
inline QVariant Date::toVariant() const
{
    // Note that we shouldn't and don't read-back here, compared to
    // most other methods, as this is only used when we perform a
    // write-back, that is we are sending our version of the data back
    // to the originating element.
    switch (storage & (HasQDate | HasQTime)) {
    case HasQDate:
        return toQDate();
    case HasQTime:
        return toQTime();
    case (HasQDate | HasQTime):
        return toQDateTime();
    default:
        return QVariant();
    }
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 621, as _ZN3QV44Date6encodeEd
namespace QV4 {
inline quint64 Date::encode(double value)
{
    if (std::isnan(value) || fabs(value) > MaxDateVal)
        return InvalidDateVal;

    // Do the addition in qint64. This way we won't overflow if value is negative
    // and we will round value in the right direction.
    // We know we can do this because we know we have more than one bit left in quint64.
    const quint64 encoded = quint64(qint64(value) + qint64(MaxDateVal));

    return encoded + Extra;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 634, as _ZN3QV44Date6encodeERK9QDateTime
namespace QV4 {
inline quint64 Date::encode(const QDateTime &dateTime)
{
    return encode(dateTime.isValid() ? dateTime.toMSecsSinceEpoch() : qt_qnan());
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 57, as local:qv4dateobject.cpp:Day
static inline double Day(double t)
{
    return ::floor(t / msPerDay);
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 62, as local:qv4dateobject.cpp:DaysInYear
static inline double DaysInYear(double y)
{
    if (::fmod(y, 4))
        return 365;

    else if (::fmod(y, 100))
        return 366;

    else if (::fmod(y, 400))
        return 365;

    return 366;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 84, as local:qv4dateobject.cpp:TimeFromYear
static inline double TimeFromYear(double y)
{
    return msPerDay * DayFromYear(y);
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 89, as local:qv4dateobject.cpp:YearFromTime
static inline double YearFromTime(double t)
{
    int y = 1970;
    y += (int) ::floor(t / (msPerDay * 365.2425));

    double t2 = TimeFromYear(y);
    return (t2 > t) ? y - 1 : ((t2 + msPerDay * DaysInYear(y)) <= t) ? y + 1 : y;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 98, as local:qv4dateobject.cpp:InLeapYear
static inline bool InLeapYear(double t)
{
    double x = DaysInYear(YearFromTime(t));
    if (x == 365)
        return 0;

    Q_ASSERT(x == 366);
    return 1;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 108, as local:qv4dateobject.cpp:DayWithinYear
static inline double DayWithinYear(double t)
{
    return Day(t) - DayFromYear(YearFromTime(t));
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 113, as local:qv4dateobject.cpp:MonthFromTime
static inline double MonthFromTime(double t)
{
    double d = DayWithinYear(t);
    double l = InLeapYear(t);

    if (d < 31.0)
        return 0;

    else if (d < 59.0 + l)
        return 1;

    else if (d < 90.0 + l)
        return 2;

    else if (d < 120.0 + l)
        return 3;

    else if (d < 151.0 + l)
        return 4;

    else if (d < 181.0 + l)
        return 5;

    else if (d < 212.0 + l)
        return 6;

    else if (d < 243.0 + l)
        return 7;

    else if (d < 273.0 + l)
        return 8;

    else if (d < 304.0 + l)
        return 9;

    else if (d < 334.0 + l)
        return 10;

    else if (d < 365.0 + l)
        return 11;

    return qt_qnan(); // ### assert?
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 157, as local:qv4dateobject.cpp:DateFromTime
static inline double DateFromTime(double t)
{
    int m = (int) QV4::Value::toInteger(MonthFromTime(t));
    double d = DayWithinYear(t);
    double l = InLeapYear(t);

    switch (m) {
    case 0: return d + 1.0;
    case 1: return d - 30.0;
    case 2: return d - 58.0 - l;
    case 3: return d - 89.0 - l;
    case 4: return d - 119.0 - l;
    case 5: return d - 150.0 - l;
    case 6: return d - 180.0 - l;
    case 7: return d - 211.0 - l;
    case 8: return d - 242.0 - l;
    case 9: return d - 272.0 - l;
    case 10: return d - 303.0 - l;
    case 11: return d - 333.0 - l;
    }

    return qt_qnan(); // ### assert
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 219, as local:qv4dateobject.cpp:MakeDay
static double MakeDay(double year, double month, double day)
{
    if (!qIsFinite(year) || !qIsFinite(month) || !qIsFinite(day))
        return qQNaN();
    year = QV4::Value::toInteger(year);
    month = QV4::Value::toInteger(month);
    day = QV4::Value::toInteger(day);

    year += ::floor(month / 12.0);

    month = ::fmod(month, 12.0);
    if (month < 0)
        month += 12.0;

    /* Quoting the spec:

       Find a value t such that YearFromTime(t) is ym and MonthFromTime(t) is mn
       and DateFromTime(t) is 1; but if this is not possible (because some
       argument is out of range), return NaN.
    */
    double first = DayFromYear(year);
    /* Beware floating-point glitches: don't test the first millisecond of a
     * year, month or day when we could test a moment firmly in the interior of
     * the interval. A rounding glitch might give the first millisecond to the
     * preceding interval.
     */
    bool leap = InLeapYear((first + 60) * msPerDay);

    first += DayFromMonth(month, leap);
    const double t = first * msPerDay + msPerDay / 2; // Noon on the first of the month
    Q_ASSERT(Day(t) == first);
    if (YearFromTime(t) != year || MonthFromTime(t) != month || DateFromTime(t) != 1) {
        qWarning("Apparently out-of-range date %.0f-%02.0f-%02.0f", year, month, day);
        return qt_qnan();
    }
    return first + day - 1;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 257, as local:qv4dateobject.cpp:MakeDate
static inline double MakeDate(double day, double time)
{
    return day * msPerDay + time;
}

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 654, as _ZN3QV44Date4initE5QTimePNS_15ExecutionEngineE
namespace QV4 {
inline void Date::init(QTime time, ExecutionEngine *engine)
{
    if (!time.isValid()) {
        storage = encode(qt_qnan()) | HasQTime;
        return;
    }

    /* We have to chose a date on which to instantiate this time.  All we really
     * care about is that it round-trips back to the same time if we extract the
     * time from it, which shall (via toQDateTime(), below) discard the date
     * part.  We need a date for which time-zone data is likely to be sane (so
     * MakeDay(0, 0, 0) was a bad choice; 2 BC, December 31st is before
     * time-zones were standardized), with no transition nearby in date.
     * QDateTime ignores DST transitions before 1970, but even then zone
     * transitions did happen; and DaylightSavingTA() will include DST, at odds
     * with QDateTime.  So pick a date since 1970 and prefer one when no zone
     * was in DST.  One such interval (according to the Olson database, at
     * least) was 1971 March 15th to April 17th.  Since converting a time to a
     * date-time without specifying a date is foolish, let's use April Fools'
     * day.
     */
    static const double d = MakeDay(1971, 3, 1);
    double t = MakeTime(time.hour(), time.minute(), time.second(), time.msec());
    storage = encode(UTC(MakeDate(d, t), engine->localTZA)) | HasQTime;
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  void QV4::Date::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Date4initEv(QV4::Date *self) {
  self->init();
}

//  void QV4::Date::init(Date date)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Date4initES0_(QV4::Date *self, const QV4::Date *date) {
  self->init(*date);
}

//  void QV4::Date::init(double value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Date4initEd(QV4::Date *self, double value) {
  self->init(value);
}

//  void QV4::Date::init(const QDateTime &dateTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Date4initERK9QDateTime(
    QV4::Date *self,
    const QDateTime *dateTime) {
  self->init(*dateTime);
}

//  void QV4::Date::init(QDate date)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Date4initE5QDate(QV4::Date *self, const QDate *date) {
  self->init(*date);
}

//  Date &QV4::Date::operator=(double value)
extern "C" Q_DECL_EXPORT
QV4::Date *ritual_ZN3QV44DateaSEd(QV4::Date *self, double value) {
  return &(self->operator=(value));
}

//  double QV4::Date::operator double() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK3QV44DatecvdEv(const QV4::Date *self) {
  return self->operator double();
}

//  QDate QV4::Date::toQDate() const
extern "C" Q_DECL_EXPORT
QDate *ritual_ZNK3QV44Date7toQDateEv(const QV4::Date *self) {
  return new QDate(self->toQDate());
}

//  QTime QV4::Date::toQTime() const
extern "C" Q_DECL_EXPORT
QTime *ritual_ZNK3QV44Date7toQTimeEv(const QV4::Date *self) {
  return new QTime(self->toQTime());
}

//  QDateTime QV4::Date::toQDateTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK3QV44Date11toQDateTimeEv(const QV4::Date *self) {
  return new QDateTime(self->toQDateTime());
}

//  QVariant QV4::Date::toVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK3QV44Date9toVariantEv(const QV4::Date *self) {
  return new QVariant(self->toVariant());
}

//  quint64 QV4::Date::encode(double value)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN3QV44Date6encodeEd(double value) {
  return QV4::Date::encode(value);
}

//  quint64 QV4::Date::encode(const QDateTime &dateTime)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN3QV44Date6encodeERK9QDateTime(const QDateTime *dateTime) {
  return QV4::Date::encode(*dateTime);
}

//  QV4::Date::~Date()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44DateD1Ev(QV4::Date *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Date::Date()
extern "C" Q_DECL_EXPORT
QV4::Date *ritual_ZN3QV44DateC1Ev() {
  return new QV4::Date();
}

//  QV4::Date::Date(const QV4::Date &other)
extern "C" Q_DECL_EXPORT
QV4::Date *ritual_ZN3QV44DateC1ERKS0_(const QV4::Date *other) {
  return new QV4::Date(*other);
}

//  reads the data member quint64 QV4::Date::storage
extern "C" Q_DECL_EXPORT
quint64 ritual_get_3QV44Date7storage(QV4::Date *self) {
  return self->storage;
}

//  writes the data member quint64 QV4::Date::storage
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Date7storage(QV4::Date *self, quint64 value) {
  self->storage = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QV4::Date::init(QTime time, ExecutionEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Date4initE5QTimePNS_15ExecutionEngineE(
    QV4::Date *self,
    const QTime *time,
    QV4::ExecutionEngine *engine) {
  self->init(*time, engine);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Date, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Date() {
  return new QMetaType(QMetaType::fromType<QV4::Date>());
}
