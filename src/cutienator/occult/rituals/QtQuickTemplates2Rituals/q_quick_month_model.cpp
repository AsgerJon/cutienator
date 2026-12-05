//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickmonthmodel_p.h,
//  Qt 6.12.0.
//  Edited by hand on 2026-11-26: added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(quicktemplates2_calendar)
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickmonthmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickmonthmodel_p.h>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qtimezone.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 12, as local:qquickmonthmodel.cpp:daysInAWeek
namespace {
static const int daysInAWeek = 7;
}  // namespace

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 13, as local:qquickmonthmodel.cpp:weeksOnACalendarMonth
namespace {
static const int weeksOnACalendarMonth = 6;
}  // namespace

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 14, as local:qquickmonthmodel.cpp:daysOnACalendarMonth
namespace {
static const int daysOnACalendarMonth = daysInAWeek * weeksOnACalendarMonth;
}  // namespace

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 193, as _ZNK16QQuickMonthModel8rowCountERK11QModelIndex
inline int QQuickMonthModel::rowCount(const QModelIndex &parent) const
{
    if (parent.isValid())
        return 0;
    return daysOnACalendarMonth;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 200, as _ZNK16QQuickMonthModel9roleNamesEv
inline QHash<int, QByteArray> QQuickMonthModel::roleNames() const
{
    QHash<int, QByteArray> roles;
    roles[DateRole] = QByteArrayLiteral("date");
    roles[DayRole] = QByteArrayLiteral("day");
    roles[TodayRole] = QByteArrayLiteral("today");
    roles[WeekNumberRole] = QByteArrayLiteral("weekNumber");
    roles[MonthRole] = QByteArrayLiteral("month");
    roles[YearRole] = QByteArrayLiteral("year");
    return roles;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 19, as local:qquickmonthmodel.cpp:QQuickMonthModelPrivate
Q_STATIC_LOGGING_CATEGORY(lcMonthModel, "qt.quick.controls.monthmodel")

class QQuickMonthModelPrivate : public QAbstractItemModelPrivate
{
    Q_DECLARE_PUBLIC(QQuickMonthModel)

public:
    QQuickMonthModelPrivate() : dates(daysOnACalendarMonth)
    {
        today = QDate::currentDate();
        month = today.month();
        year = today.year();
    }

    bool populate(int month, int year, const QLocale &locale, bool force = false);

    int month;
    int year;
    QString title;
    QLocale locale;
    QList<QDateTime> dates;
    QDate today;
};

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 43, as local:qquickmonthmodel.cpp:QQuickMonthModelPrivate::populate
inline bool QQuickMonthModelPrivate::populate(int m, int y, const QLocale &l, bool force)
{
    Q_Q(QQuickMonthModel);
    if (!force && m == month && y == year && l.firstDayOfWeek() == locale.firstDayOfWeek())
        return false;

    // The actual first (1st) day of the month.
    const QDate firstDayOfMonthDate = QDate(y, m, 1);
    // QDate is converted to local time when converted to a JavaScript Date,
    // so if we stored our dates as QDates, it's possible that the date provided
    // to delegates will be wrong in certain timezones:
    // e.g. 00:00 UTC converted to UTC-8 is 16:00 the day before.
    // To account for this, we store our dates as local QDateTimes.
    const QDateTime firstDayOfMonthDateTime = firstDayOfMonthDate.startOfDay();
    int difference = ((firstDayOfMonthDate.dayOfWeek() - l.firstDayOfWeek()) + 7) % 7;
    // The first day to display should never be the 1st of the month, as we want some days from
    // the previous month to be visible.
    if (difference == 0)
        difference += 7;
    const QDateTime firstDateToDisplay = firstDayOfMonthDateTime.addDays(-difference);

    today = QDate::currentDate();
    for (int i = 0; i < daysOnACalendarMonth; ++i)
        dates[i] = firstDateToDisplay.addDays(i);

    q->setTitle(l.standaloneMonthName(m) + QStringLiteral(" ") + QString::number(y));

    qCDebug(lcMonthModel) << "populated model for month" << m << "year" << y << "locale" << locale
        << "firstDayOfMonthDateTime" << firstDayOfMonthDateTime;

    return true;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 163, as _ZNK16QQuickMonthModel4dataERK11QModelIndexi
inline QVariant QQuickMonthModel::data(const QModelIndex &index, int role) const
{
    Q_D(const QQuickMonthModel);
    if (index.isValid() && index.row() < daysOnACalendarMonth) {
        const QDateTime dateTime = d->dates.at(index.row());
        // As mentioned in populate, we store dates whose time is adjusted
        // by the timezone offset, so we need to convert back to local time
        // to get the correct date if the conversion to JavaScript's Date
        // isn't being done for us.
        const QDate date = d->dates.at(index.row()).toLocalTime().date();
        switch (role) {
        case DateRole:
            return dateTime;
        case DayRole:
            return date.day();
        case TodayRole:
            return date == d->today;
        case WeekNumberRole:
            return date.weekNumber();
        case MonthRole:
            return date.month() - 1;
        case YearRole:
            return date.year();
        default:
            break;
        }
    }
    return QVariant();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 83, as _ZNK16QQuickMonthModel5monthEv
inline int QQuickMonthModel::month() const
{
    Q_D(const QQuickMonthModel);
    return d->month;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 100, as _ZNK16QQuickMonthModel4yearEv
inline int QQuickMonthModel::year() const
{
    Q_D(const QQuickMonthModel);
    return d->year;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 117, as _ZNK16QQuickMonthModel6localeEv
inline QLocale QQuickMonthModel::locale() const
{
    Q_D(const QQuickMonthModel);
    return d->locale;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 134, as _ZNK16QQuickMonthModel5titleEv
inline QString QQuickMonthModel::title() const
{
    Q_D(const QQuickMonthModel);
    return d->title;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 149, as _ZNK16QQuickMonthModel6dateAtEi
inline QDateTime QQuickMonthModel::dateAt(int index) const
{
    Q_D(const QQuickMonthModel);
    return d->dates.value(index);
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 155, as _ZNK16QQuickMonthModel7indexOfE9QDateTime
inline int QQuickMonthModel::indexOf(QDateTime date) const
{
    Q_D(const QQuickMonthModel);
    if (date < d->dates.first() || date > d->dates.last())
        return -1;
    return qMax(qint64(0), d->dates.first().daysTo(date));
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QQuickMonthModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQuickMonthModel10metaObjectEv(
    const QQuickMonthModel *self) {
  return self->metaObject();
}

//  void *QQuickMonthModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQuickMonthModel11qt_metacastEPKc(
    QQuickMonthModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickMonthModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQuickMonthModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickMonthModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QHash<int, QByteArray> QQuickMonthModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK16QQuickMonthModel9roleNamesEv(
    const QQuickMonthModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  QVariant QQuickMonthModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQuickMonthModel4dataERK11QModelIndexi(
    const QQuickMonthModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  int QQuickMonthModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMonthModel8rowCountERK11QModelIndex(
    const QQuickMonthModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  void QQuickMonthModel::monthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMonthModel12monthChangedEv(QQuickMonthModel *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthModel")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "monthChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "monthChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthModel::yearChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMonthModel11yearChangedEv(QQuickMonthModel *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthModel")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "yearChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "yearChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthModel::localeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMonthModel13localeChangedEv(QQuickMonthModel *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthModel")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "localeChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "localeChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthModel::titleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMonthModel12titleChangedEv(QQuickMonthModel *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthModel")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "titleChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "titleChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QQuickMonthModelPrivate *QQuickMonthModel::d_func()
extern "C" Q_DECL_EXPORT
QQuickMonthModelPrivate *ritual_ZN16QQuickMonthModel6d_funcEv(
    QQuickMonthModel *self) {
  return self->d_func();
}

//  const QQuickMonthModelPrivate *QQuickMonthModel::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickMonthModelPrivate *ritual_ZNK16QQuickMonthModel6d_funcEv(
    const QQuickMonthModel *self) {
  return self->d_func();
}

//  int QQuickMonthModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK16QQuickMonthModel8rowCountERK11QModelIndex(
    const QQuickMonthModel *self,
    const QModelIndex *parent) {
  return self->QQuickMonthModel::rowCount(*parent);
}

#endif  // QT_CONFIG(quicktemplates2_calendar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlocale.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>

#if QT_CONFIG(quicktemplates2_calendar)

//  int QQuickMonthModel::month() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMonthModel5monthEv(const QQuickMonthModel *self) {
  return self->month();
}

//  int QQuickMonthModel::year() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMonthModel4yearEv(const QQuickMonthModel *self) {
  return self->year();
}

//  QLocale QQuickMonthModel::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK16QQuickMonthModel6localeEv(
    const QQuickMonthModel *self) {
  return new QLocale(self->locale());
}

//  QString QQuickMonthModel::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QQuickMonthModel5titleEv(const QQuickMonthModel *self) {
  return new QString(self->title());
}

//  QDateTime QQuickMonthModel::dateAt(int index) const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK16QQuickMonthModel6dateAtEi(
    const QQuickMonthModel *self,
    int index) {
  return new QDateTime(self->dateAt(index));
}

//  int QQuickMonthModel::indexOf(QDateTime date) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMonthModel7indexOfE9QDateTime(
    const QQuickMonthModel *self,
    const QDateTime *date) {
  return self->indexOf(*date);
}

#endif  // QT_CONFIG(quicktemplates2_calendar)
