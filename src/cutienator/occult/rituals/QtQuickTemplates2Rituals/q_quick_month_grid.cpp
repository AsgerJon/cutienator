//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickmonthgrid_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(quicktemplates2_calendar)
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickmonthgrid_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdatetime.h>
#include <QtCore/qrect.h>
#include <QtCore/qlocale.h>
#include <QtCore/qmargins.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickmonthmodel_p.h>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qtimezone.h>
#include <QtQuickTemplates2/private/qquickmonthgrid_p.h>
#include <QtQuickTemplates2/private/qquickmonthmodel_p.h>
#include <QtGui/qstylehints.h>
#include <QtGui/qguiapplication.h>
#include <QtQuickTemplates2/private/qquickcontrol_p_p.h>
#include <QtQml/qqmlinfo.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 79, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate
class QQuickMonthGridPrivate : public QQuickControlPrivate
{
    Q_DECLARE_PUBLIC(QQuickMonthGrid)

public:
    QQuickMonthGridPrivate() : pressTimer(0), pressedItem(nullptr), model(nullptr), delegate(nullptr) { }

    void resizeItems();

    QQuickItem *cellAt(const QPointF &pos) const;
    QDateTime dateOf(QQuickItem *cell) const;

    void updatePress(const QPointF &pos);
    void clearPress(bool clicked);

    bool handlePress(const QPointF &point, ulong timestamp) override;
    bool handleMove(const QPointF &point, ulong timestamp) override;
    bool handleRelease(const QPointF &point, ulong timestamp) override;
    void handleUngrab() override;

    QString title;
    QVariant source;

    // Only the date matters, but we have to store it as QDateTime for compatibility
    // with Date: QTBUG-72208. See QQuickMonthModelPrivate::populate for more info.
    QDateTime pressedDate;
    int pressTimer;
    QQuickItem *pressedItem;
    QQuickMonthModel *model;
    QQmlComponent *delegate;
};

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 111, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::resizeItems
inline void QQuickMonthGridPrivate::resizeItems()
{
    if (!contentItem)
        return;

    QSizeF itemSize;
    itemSize.setWidth((contentItem->width() - 6 * spacing) / 7);
    itemSize.setHeight((contentItem->height() - 5 * spacing) / 6);

    const auto childItems = contentItem->childItems();
    for (QQuickItem *item : childItems) {
        if (!QQuickItemPrivate::get(item)->isTransparentForPositioner())
            item->setSize(itemSize);
    }
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 127, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::cellAt
inline QQuickItem *QQuickMonthGridPrivate::cellAt(const QPointF &pos) const
{
    Q_Q(const QQuickMonthGrid);
    if (contentItem) {
        QPointF mapped = q->mapToItem(contentItem, pos);
        return contentItem->childAt(mapped.x(), mapped.y());
    }
    return nullptr;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 137, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::dateOf
inline QDateTime QQuickMonthGridPrivate::dateOf(QQuickItem *cell) const
{
    if (contentItem)
        return model->dateAt(contentItem->childItems().indexOf(cell));
    return {};
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 144, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::updatePress
inline void QQuickMonthGridPrivate::updatePress(const QPointF &pos)
{
    Q_Q(QQuickMonthGrid);
    clearPress(false);
    pressedItem = cellAt(pos);
    pressedDate = dateOf(pressedItem);
    if (pressedDate.isValid())
        emit q->pressed(pressedDate);
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 154, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::clearPress
inline void QQuickMonthGridPrivate::clearPress(bool clicked)
{
    Q_Q(QQuickMonthGrid);
    if (pressedDate.isValid()) {
        emit q->released(pressedDate);
        if (clicked)
            emit q->clicked(pressedDate);
    }
    pressedDate = {};
    pressedItem = nullptr;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 166, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::handlePress
inline bool QQuickMonthGridPrivate::handlePress(const QPointF &point, ulong timestamp)
{
    Q_Q(QQuickMonthGrid);
    QQuickControlPrivate::handlePress(point, timestamp);
    updatePress(point);
    if (pressedDate.isValid())
        pressTimer = q->startTimer(qGuiApp->styleHints()->mousePressAndHoldInterval());
    return true;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 176, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::handleMove
inline bool QQuickMonthGridPrivate::handleMove(const QPointF &point, ulong timestamp)
{
    QQuickControlPrivate::handleMove(point, timestamp);
    updatePress(point);
    return true;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 183, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::handleRelease
inline bool QQuickMonthGridPrivate::handleRelease(const QPointF &point, ulong timestamp)
{
    QQuickControlPrivate::handleRelease(point, timestamp);
    clearPress(true);
    return true;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 190, as local:qquickmonthgrid.cpp:QQuickMonthGridPrivate::handleUngrab
inline void QQuickMonthGridPrivate::handleUngrab()
{
    QQuickControlPrivate::handleUngrab();
    clearPress(false);
}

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

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 351, as _ZN15QQuickMonthGrid17componentCompleteEv
inline void QQuickMonthGrid::componentComplete()
{
    Q_D(QQuickMonthGrid);
    QQuickControl::componentComplete();
    d->resizeItems();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 358, as _ZN15QQuickMonthGrid14geometryChangeERK6QRectFS2_
inline void QQuickMonthGrid::geometryChange(const QRectF &newGeometry, const QRectF &oldGeometry)
{
    Q_D(QQuickMonthGrid);
    QQuickControl::geometryChange(newGeometry, oldGeometry);
    if (isComponentComplete())
        d->resizeItems();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 366, as _ZN15QQuickMonthGrid12localeChangeERK7QLocaleS2_
inline void QQuickMonthGrid::localeChange(const QLocale &newLocale, const QLocale &oldLocale)
{
    Q_D(QQuickMonthGrid);
    QQuickControl::localeChange(newLocale, oldLocale);
    d->model->setLocale(newLocale);
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 373, as _ZN15QQuickMonthGrid13paddingChangeERK9QMarginsFS2_
inline void QQuickMonthGrid::paddingChange(const QMarginsF &newPadding, const QMarginsF &oldPadding)
{
    Q_D(QQuickMonthGrid);
    QQuickControl::paddingChange(newPadding, oldPadding);
    if (isComponentComplete())
        d->resizeItems();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 381, as _ZN15QQuickMonthGrid12updatePolishEv
inline void QQuickMonthGrid::updatePolish()
{
    Q_D(QQuickMonthGrid);
    QQuickControl::updatePolish();
    d->resizeItems();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 388, as _ZN15QQuickMonthGrid10timerEventEP11QTimerEvent
inline void QQuickMonthGrid::timerEvent(QTimerEvent *event)
{
    Q_D(QQuickMonthGrid);
    if (event->timerId() == d->pressTimer) {
        if (d->pressedDate.isValid())
            emit pressAndHold(d->pressedDate);
        killTimer(d->pressTimer);
    }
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

//  from ../qtdeclarative/src/quicktemplates/qquickmonthmodel.cpp, line 134, as _ZNK16QQuickMonthModel5titleEv
inline QString QQuickMonthModel::title() const
{
    Q_D(const QQuickMonthModel);
    return d->title;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 224, as _ZNK15QQuickMonthGrid5monthEv
inline int QQuickMonthGrid::month() const
{
    Q_D(const QQuickMonthGrid);
    return d->model->month() - 1;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 248, as _ZNK15QQuickMonthGrid4yearEv
inline int QQuickMonthGrid::year() const
{
    Q_D(const QQuickMonthGrid);
    return d->model->year();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 271, as _ZNK15QQuickMonthGrid6sourceEv
inline QVariant QQuickMonthGrid::source() const
{
    Q_D(const QQuickMonthGrid);
    return d->source;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 295, as _ZNK15QQuickMonthGrid5titleEv
inline QString QQuickMonthGrid::title() const
{
    Q_D(const QQuickMonthGrid);
    if (d->title.isNull())
        return d->model->title();
    return d->title;
}

//  from ../qtdeclarative/src/quicktemplates/qquickmonthgrid.cpp, line 336, as _ZNK15QQuickMonthGrid8delegateEv
inline QQmlComponent *QQuickMonthGrid::delegate() const
{
    Q_D(const QQuickMonthGrid);
    return d->delegate;
}
//  -----------------------------------------------------------------------

//  Only a class built on QQuickMonthGrid may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickMonthGrid : QQuickMonthGrid {
  using QQuickMonthGrid::componentComplete;
  using QQuickMonthGrid::geometryChange;
  using QQuickMonthGrid::paddingChange;
  using QQuickMonthGrid::updatePolish;
};

//  const QMetaObject *QQuickMonthGrid::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QQuickMonthGrid10metaObjectEv(
    const QQuickMonthGrid *self) {
  return self->metaObject();
}

//  void *QQuickMonthGrid::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QQuickMonthGrid11qt_metacastEPKc(
    QQuickMonthGrid *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickMonthGrid::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QQuickMonthGrid11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickMonthGrid *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQuickMonthGrid::monthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid12monthChangedEv(QQuickMonthGrid *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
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

//  void QQuickMonthGrid::yearChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid11yearChangedEv(QQuickMonthGrid *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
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

//  void QQuickMonthGrid::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid13sourceChangedEv(QQuickMonthGrid *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "sourceChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "sourceChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthGrid::titleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid12titleChangedEv(QQuickMonthGrid *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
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

//  void QQuickMonthGrid::delegateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid15delegateChangedEv(QQuickMonthGrid *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "delegateChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "delegateChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthGrid::pressed(QDateTime date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid7pressedE9QDateTime(
    QQuickMonthGrid *self,
    const QDateTime *date) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "pressed(QDateTime)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "pressed(QDateTime)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(date)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthGrid::released(QDateTime date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid8releasedE9QDateTime(
    QQuickMonthGrid *self,
    const QDateTime *date) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "released(QDateTime)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "released(QDateTime)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(date)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthGrid::clicked(QDateTime date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid7clickedE9QDateTime(
    QQuickMonthGrid *self,
    const QDateTime *date) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "clicked(QDateTime)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "clicked(QDateTime)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(date)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthGrid::pressAndHold(QDateTime date)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid12pressAndHoldE9QDateTime(
    QQuickMonthGrid *self,
    const QDateTime *date) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickMonthGrid")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "pressAndHold(QDateTime)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "pressAndHold(QDateTime)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(date)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickMonthGrid::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid17componentCompleteEv(QQuickMonthGrid *self) {
  self->componentComplete();
}

//  void QQuickMonthGrid::geometryChange(const QRectF &newGeometry, const
//      QRectF &oldGeometry)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid14geometryChangeERK6QRectFS2_(
    QQuickMonthGrid *self,
    const QRectF *newGeometry,
    const QRectF *oldGeometry) {
  self->geometryChange(*newGeometry, *oldGeometry);
}

//  void QQuickMonthGrid::localeChange(const QLocale &newLocale, const
//      QLocale &oldLocale)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid12localeChangeERK7QLocaleS2_(
    QQuickMonthGrid *self,
    const QLocale *newLocale,
    const QLocale *oldLocale) {
  self->localeChange(*newLocale, *oldLocale);
}

//  void QQuickMonthGrid::paddingChange(const QMarginsF &newPadding, const
//      QMarginsF &oldPadding)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid13paddingChangeERK9QMarginsFS2_(
    QQuickMonthGrid *self,
    const QMarginsF *newPadding,
    const QMarginsF *oldPadding) {
  self->paddingChange(*newPadding, *oldPadding);
}

//  void QQuickMonthGrid::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid12updatePolishEv(QQuickMonthGrid *self) {
  self->updatePolish();
}

//  void QQuickMonthGrid::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickMonthGrid10timerEventEP11QTimerEvent(
    QQuickMonthGrid *self,
    QTimerEvent *event) {
  self->timerEvent(event);
}

//  QQuickMonthGridPrivate *QQuickMonthGrid::d_func()
extern "C" Q_DECL_EXPORT
QQuickMonthGridPrivate *ritual_ZN15QQuickMonthGrid6d_funcEv(
    QQuickMonthGrid *self) {
  return self->d_func();
}

//  const QQuickMonthGridPrivate *QQuickMonthGrid::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickMonthGridPrivate *ritual_ZNK15QQuickMonthGrid6d_funcEv(
    const QQuickMonthGrid *self) {
  return self->d_func();
}

//  void QQuickMonthGrid::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QQuickMonthGrid17componentCompleteEv(
    QQuickMonthGrid *self) {
  static_cast<OwnQQuickMonthGrid *>(self)->OwnQQuickMonthGrid::componentComplete();
}

//  void QQuickMonthGrid::geometryChange(const QRectF &newGeometry, const
//      QRectF &oldGeometry)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QQuickMonthGrid14geometryChangeERK6QRectFS2_(
    QQuickMonthGrid *self,
    const QRectF *newGeometry,
    const QRectF *oldGeometry) {
  static_cast<OwnQQuickMonthGrid *>(self)->OwnQQuickMonthGrid::geometryChange(
      *newGeometry,
      *oldGeometry);
}

//  void QQuickMonthGrid::paddingChange(const QMarginsF &newPadding, const
//      QMarginsF &oldPadding)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QQuickMonthGrid13paddingChangeERK9QMarginsFS2_(
    QQuickMonthGrid *self,
    const QMarginsF *newPadding,
    const QMarginsF *oldPadding) {
  static_cast<OwnQQuickMonthGrid *>(self)->OwnQQuickMonthGrid::paddingChange(
      *newPadding,
      *oldPadding);
}

//  void QQuickMonthGrid::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QQuickMonthGrid12updatePolishEv(QQuickMonthGrid *self) {
  static_cast<OwnQQuickMonthGrid *>(self)->OwnQQuickMonthGrid::updatePolish();
}

#endif  // QT_CONFIG(quicktemplates2_calendar)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>

#if QT_CONFIG(quicktemplates2_calendar)

//  int QQuickMonthGrid::month() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQuickMonthGrid5monthEv(const QQuickMonthGrid *self) {
  return self->month();
}

//  int QQuickMonthGrid::year() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQuickMonthGrid4yearEv(const QQuickMonthGrid *self) {
  return self->year();
}

//  QVariant QQuickMonthGrid::source() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QQuickMonthGrid6sourceEv(const QQuickMonthGrid *self) {
  return new QVariant(self->source());
}

//  QString QQuickMonthGrid::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QQuickMonthGrid5titleEv(const QQuickMonthGrid *self) {
  return new QString(self->title());
}

//  QQmlComponent *QQuickMonthGrid::delegate() const
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZNK15QQuickMonthGrid8delegateEv(
    const QQuickMonthGrid *self) {
  return self->delegate();
}

#endif  // QT_CONFIG(quicktemplates2_calendar)
