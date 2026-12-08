//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4dateobject_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4dateobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdatetime.h>
#include <QtCore/qtimezone.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4dateobject_p.h>
#include <QtQml/private/qv4runtime_p.h>
#include <QtQml/private/qv4symbol_p.h>
#include <QtCore/QDebug>
#include <QtCore/QDateTime>
#include <QtCore/private/qlocaltime_p.h>
#include <QtCore/QStringList>
#include <QtCore/QTimeZone>
#include <QtQml/private/qv4referenceobject_p.h>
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

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 761, as _ZN3QV410DateObject14dateTimeToDateERK9QDateTime
namespace QV4 {
inline QDate DateObject::dateTimeToDate(const QDateTime &dateTime)
{
    // If the Date object was parse()d from a string with no time part
    // or zone specifier it's really the UTC start of the relevant day,
    // but it's here represented as a local time, which may fall in the
    // preceding day. See QTBUG-92466 for the gory details.
    const auto utc = dateTime.toUTC();
    if (utc.date() != dateTime.date() && utc.addSecs(-1).date() == dateTime.date())
        return utc.date();

    // This may, of course, be The Wrong Thing if the date was
    // constructed as a full local date-time that happens to coincide
    // with the start of a UTC day; however, that would be an odd value
    // to give to something that, apparently, someone thinks belongs in
    // a QDate.
    return dateTime.date();
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 746, as _ZN3QV410DateObject19timestampToDateTimeEd9QTimeZone
namespace QV4 {
inline QDateTime DateObject::timestampToDateTime(double timestamp, QTimeZone zone)
{
    return ToDateTime(timestamp, zone);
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

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 562, as local:qv4dateobject.cpp:ToString
static inline QString ToString(double t, double localTZA)
{
    if (std::isnan(t))
        return QStringLiteral("Invalid Date");
    QString str = ToDateTime(t, QTimeZone::LocalTime).toString() + QLatin1String(" GMT");
    double tzoffset = localTZA + DaylightSavingTA(t, localTZA);
    if (tzoffset) {
        int hours = static_cast<int>(::fabs(tzoffset) / 1000 / 60 / 60);
        int mins = int(::fabs(tzoffset) / 1000 / 60) % 60;
        str.append(QLatin1Char((tzoffset > 0) ?  '+' : '-'));
        if (hours < 10)
            str.append(QLatin1Char('0'));
        str.append(QString::number(hours));
        if (mins < 10)
            str.append(QLatin1Char('0'));
        str.append(QString::number(mins));
    }
    return str;
}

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

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 690, as _ZNK3QV44Date11toQDateTimeEv
namespace QV4 {
inline QDateTime Date::toQDateTime() const
{
    return ToDateTime(operator double(), QTimeZone::LocalTime);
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

//  from ../qtdeclarative/src/qml/jsruntime/qv4referenceobject.cpp, line 553, as _ZN3QV415ReferenceObject13shouldConnectEPNS_4Heap15ReferenceObjectE
namespace QV4 {
inline bool ReferenceObject::shouldConnect(Heap::ReferenceObject *ref)
{
    if (ref->isAlwaysDirty())
        return false;

    // We want to connect when we are reading the reference object from a statement that is not
    // its creation statement. In other words, when first storing it in a variable and then
    // reusing it, potentially multiple times. This ensures that the cost of the connection itself
    // is only paid when the user separated the declaration from the usage in their code, in the
    // hope that this catches more complex and frequent uses, like accesses in a loop, where
    // unnecessary copies would impact performance more significantly, and not one time accesses.
    if (CppStackFrame *frame = ref->internalClass->engine->currentStackFrame) {
        const auto *refObject = static_cast<Heap::ReferenceObject *>(ref);
        if (frame->v4Function && frame->v4Function == refObject->function()
            && frame->statementNumber() == refObject->statementIndex()) {
            return false;
        }
    }
    return true;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4referenceobject.cpp, line 574, as _ZN3QV415ReferenceObject7connectEPNS_4Heap15ReferenceObjectE
namespace QV4 {
inline void ReferenceObject::connect(Heap::ReferenceObject *ref)
{
    int property = ref->property();
    Heap::Object *object = ref->object();

    while (object
           && object->internalClass->vtable->type != Managed::Type_V4QObjectWrapper
           && object->internalClass->vtable->type != Managed::Type_QMLTypeWrapper)
    {
        const auto type = object->internalClass->vtable->type;
        if (type != Managed::Type_V4ReferenceObject
            && type != Managed::Type_V4Sequence
            && type != Managed::Type_DateObject
            && type != Managed::Type_QMLValueTypeWrapper) {
            break;
        }

        property = static_cast<QV4::Heap::ReferenceObject *>(object)->property();
        object = static_cast<QV4::Heap::ReferenceObject *>(object)->object();
    }

    const auto doConnect = [&](auto wrapper) {
        // The object may be valid on the first read but not on the second, check for that.
        if (QObject *obj = wrapper->object()) {
            auto *refObject = static_cast<Heap::ReferenceObject *>(ref);

            auto *qmlEngine = object->internalClass->engine->qmlEngine();
            if (qmlEngine && obj->metaObject()->property(property).isBindable())
                refObject->connectToBindable(obj, property, qmlEngine);
            else if (qmlEngine && obj->metaObject()->property(property).hasNotifySignal())
                refObject->connectToNotifySignal(obj, property, qmlEngine);
        }
    };

    if (object && object->internalClass->vtable->type == Managed::Type_V4QObjectWrapper) {
        doConnect(static_cast<QV4::Heap::QObjectWrapper *>(object));
    } else if (object && object->internalClass->vtable->type == Managed::Type_QMLTypeWrapper) {
        auto wrapper = static_cast<QV4::Heap::QQmlTypeWrapper *>(object);
        Scope scope(object->internalClass->engine);
        Scoped<QV4::QQmlTypeWrapper> scopedWrapper(scope, wrapper);
        doConnect(scopedWrapper);
    }

    if (!ref->isConnected()) {
        // Mark AlwaysDirty to prevent further connection failures on every read
        ref->setAlwaysDirty(true);
    }
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 649, as _ZN3QV44Date4initE5QDate
namespace QV4 {
inline void Date::init(QDate date)
{
    storage = encode(date.startOfDay(QTimeZone::UTC)) | HasQDate;
}
}  // namespace QV4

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

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 644, as _ZN3QV44Date4initERK9QDateTime
namespace QV4 {
inline void Date::init(const QDateTime &when)
{
    storage = encode(when) | HasQDate | HasQTime;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 639, as _ZN3QV44Date4initEd
namespace QV4 {
inline void Date::init(double value)
{
    storage = encode(value);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 786, as _ZN3QV44Heap10DateObject10setVariantERK8QVariant
namespace QV4 {
inline bool Heap::DateObject::setVariant(const QVariant &variant)
{
    const QMetaType variantReferenceType = variant.metaType();
    switch (variantReferenceType.id()) {
    case QMetaType::Double:
        m_date.init(*static_cast<const double *>(variant.constData()));
        break;
    case QMetaType::QDate:
        m_date.init(*static_cast<const QDate *>(variant.constData()));
        break;
    case QMetaType::QTime:
        m_date.init(*static_cast<const QTime *>(variant.constData()), internalClass->engine);
        break;
    case QMetaType::QDateTime:
        m_date.init(*static_cast<const QDateTime *>(variant.constData()));
        break;
    default:
        return false;
    }

    return true;
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 634, as _ZN3QV44Date6encodeERK9QDateTime
namespace QV4 {
inline quint64 Date::encode(const QDateTime &dateTime)
{
    return encode(dateTime.isValid() ? dateTime.toMSecsSinceEpoch() : qt_qnan());
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4referenceobject.cpp, line 539, as _ZN3QV44Heap15ReferenceObject17connectToBindableEP7QObjectiP10QQmlEngine
namespace QV4 {
inline void Heap::ReferenceObject::connectToBindable(QObject *obj, int property, QQmlEngine *engine)
{
    Q_ASSERT(obj);
    Q_ASSERT(engine);

    Q_ASSERT(!referenceEndpoint);
    Q_ASSERT(!bindableNotifier);

    bindableNotifier = new QPropertyNotifier(obj->metaObject()->property(property).bindable(obj)
                                                     .addNotifier([this](){ setDirty(true); }));
    new (onDelete) QMetaObject::Connection(
            QObject::connect(obj, &QObject::destroyed, obj, [this]() { setDirty(true); }));
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4referenceobject.cpp, line 493, as _ZN3QV44Heap15ReferenceObject21connectToNotifySignalEP7QObjectiP10QQmlEngine
namespace QV4 {
inline void Heap::ReferenceObject::connectToNotifySignal(QObject *obj, int property, QQmlEngine *engine)
{
    Q_ASSERT(obj);
    Q_ASSERT(engine);

    Q_ASSERT(!referenceEndpoint);
    Q_ASSERT(!bindableNotifier);

    referenceEndpoint = new ReferenceObjectEndpoint(this);

    // Connect and signal emission work on "signal indexes". Those are different from "method
    // indexes".
    // The public MetaObject interface can, generally, give us the "method index" of the notify
    // signal.
    // Quite unintuitively, this is true for "notifySignalIndex". As the "method index" and the
    // "signal index" can be different, connecting the "method index" of the notify signal can
    // incur in issues when the signal is being emitted and checking for connected endpoints.
    // For example, we might be connected to the "method index" of the notify signal for the
    // property and end up checking for the subscribers of a different signal when the notify
    // signal is emitted, due to the different meaning of the same index.
    // Thus we pass by the private interface to ensure that we are connecting based on the "signal
    // index" instead.
    const int index = QMetaObjectPrivate::signalIndex(obj->metaObject()->property(property)
                                                                    .notifySignal());
    QQmlData::connectEndpoint(referenceEndpoint, obj, index, engine);

    // When the object that is being referenced is destroyed, we
    // need to ensure that one additional read is performed to
    // invalidate the data we hold.
    // As the object might be destroyed in a way that doesn't
    // trigger the notify signal for the relevant property, we react
    // directly to the destruction itself.
    // We use a plain connection instead of a QQmlNotifierEndpoint
    // based connection as, currently, declarative-side signals are
    // always discarded during destruction (see
    // QQmlData::signalEmitted).
    // In theory it should be possible to relax that condition for
    // the destroy signal specifically, which should allow a more
    // optimized way of connecting.
    // Nonetheless this seems to be the only place where we have
    // this kind of need, and thus go for the simpler solution,
    // which can be changed later if the need arises.
    new (onDelete) QMetaObject::Connection(
            QObject::connect(obj, &QObject::destroyed, obj, [this](){ setDirty(true); }));
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 720, as _ZNK3QV410DateObject8toStringEv
namespace QV4 {
inline QString DateObject::toString() const
{
    if (d()->isAttachedToProperty())
        d()->readReference();
    return ToString(d()->date(), engine()->localTZA);
}
}  // namespace QV4

//  from ../qtdeclarative/src/qml/jsruntime/qv4dateobject.cpp, line 751, as _ZN3QV410DateObject21componentsToTimestampEdddddddPNS_15ExecutionEngineE
namespace QV4 {
inline double DateObject::componentsToTimestamp(
        double year, double month, double day, double hours,
        double mins, double secs, double ms, ExecutionEngine *v4)
{
    if (year >= 0 && year <= 99)
        year += 1900;
    const double t = MakeDate(MakeDay(year, month, day), MakeTime(hours, mins, secs, ms));
    return UTC(t, v4->localTZA);
}
}  // namespace QV4
//  -----------------------------------------------------------------------

//  void QV4::DateObject::__dataTest()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410DateObject10__dataTestEv(QV4::DateObject *self) {
  self->__dataTest();
}

//  QV4::Heap::DateObject *QV4::DateObject::d_unchecked() const
extern "C" Q_DECL_EXPORT
QV4::Heap::DateObject *ritual_ZNK3QV410DateObject11d_uncheckedEv(
    const QV4::DateObject *self) {
  return self->d_unchecked();
}

//  QV4::Heap::DateObject *QV4::DateObject::d() const
extern "C" Q_DECL_EXPORT
QV4::Heap::DateObject *ritual_ZNK3QV410DateObject1dEv(
    const QV4::DateObject *self) {
  return self->d();
}

//  QV4::Object *QV4::DateObject::defaultPrototype(QV4::ExecutionEngine *e)
extern "C" Q_DECL_EXPORT
QV4::Object *ritual_ZN3QV410DateObject16defaultPrototypeEPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *e) {
  return QV4::DateObject::defaultPrototype(e);
}

//  double QV4::DateObject::date() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK3QV410DateObject4dateEv(const QV4::DateObject *self) {
  return self->date();
}

//  QDateTime QV4::DateObject::toQDateTime() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK3QV410DateObject11toQDateTimeEv(
    const QV4::DateObject *self) {
  return new QDateTime(self->toQDateTime());
}

//  QDate QV4::DateObject::dateTimeToDate(const QDateTime &dateTime)
extern "C" Q_DECL_EXPORT
QDate *ritual_ZN3QV410DateObject14dateTimeToDateERK9QDateTime(
    const QDateTime *dateTime) {
  return new QDate(QV4::DateObject::dateTimeToDate(*dateTime));
}

//  QDateTime QV4::DateObject::timestampToDateTime(double timestamp,
//      QTimeZone zone)
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZN3QV410DateObject19timestampToDateTimeEd9QTimeZone(
    double timestamp,
    const QTimeZone *zone) {
  return new QDateTime(
      QV4::DateObject::timestampToDateTime(
          timestamp,
          *zone));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qstring.h>

//  void QV4::DateObject::setDate(double date)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV410DateObject7setDateEd(
    QV4::DateObject *self,
    double date) {
  self->setDate(date);
}

//  QString QV4::DateObject::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK3QV410DateObject8toStringEv(const QV4::DateObject *self) {
  return new QString(self->toString());
}

//  double QV4::DateObject::componentsToTimestamp(double year, double month,
//      double day, double hours, double mins, double secs, double ms,
//      ExecutionEngine *v4)
extern "C" Q_DECL_EXPORT
double ritual_ZN3QV410DateObject21componentsToTimestampEdddddddPNS_15ExecutionEngineE(
    double year,
    double month,
    double day,
    double hours,
    double mins,
    double secs,
    double ms,
    QV4::ExecutionEngine *v4) {
  return QV4::DateObject::componentsToTimestamp(
      year,
      month,
      day,
      hours,
      mins,
      secs,
      ms,
      v4);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::DateObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_DateObject() {
  return new QMetaType(QMetaType::fromType<QV4::DateObject>());
}
