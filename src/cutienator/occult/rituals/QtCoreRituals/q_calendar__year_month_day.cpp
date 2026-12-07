//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcalendar.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcalendar.h>

//  QCalendar::YearMonthDay::YearMonthDay()
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_ZN9QCalendar12YearMonthDayC1Ev() {
  return new QCalendar::YearMonthDay();
}

//  QCalendar::YearMonthDay::YearMonthDay(int y, int m, int d)
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_ZN9QCalendar12YearMonthDayC1Eiii(
    int y,
    int m,
    int d) {
  return new QCalendar::YearMonthDay(y, m, d);
}

//  bool QCalendar::YearMonthDay::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QCalendar12YearMonthDay7isValidEv(
    const QCalendar::YearMonthDay *self) {
  return self->isValid();
}

//  QCalendar::YearMonthDay::~YearMonthDay()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QCalendar12YearMonthDayD1Ev(QCalendar::YearMonthDay *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCalendar::YearMonthDay::YearMonthDay(const QCalendar::YearMonthDay
//      &other)
extern "C" Q_DECL_EXPORT
QCalendar::YearMonthDay *ritual_ZN9QCalendar12YearMonthDayC1ERKS0_(
    const QCalendar::YearMonthDay *other) {
  return new QCalendar::YearMonthDay(*other);
}

//  reads the data member int QCalendar::YearMonthDay::year
extern "C" Q_DECL_EXPORT
int ritual_get_9QCalendar12YearMonthDay4year(QCalendar::YearMonthDay *self) {
  return self->year;
}

//  writes the data member int QCalendar::YearMonthDay::year
extern "C" Q_DECL_EXPORT
void ritual_set_9QCalendar12YearMonthDay4year(
    QCalendar::YearMonthDay *self,
    int value) {
  self->year = value;
}

//  reads the data member int QCalendar::YearMonthDay::month
extern "C" Q_DECL_EXPORT
int ritual_get_9QCalendar12YearMonthDay5month(
    QCalendar::YearMonthDay *self) {
  return self->month;
}

//  writes the data member int QCalendar::YearMonthDay::month
extern "C" Q_DECL_EXPORT
void ritual_set_9QCalendar12YearMonthDay5month(
    QCalendar::YearMonthDay *self,
    int value) {
  self->month = value;
}

//  reads the data member int QCalendar::YearMonthDay::day
extern "C" Q_DECL_EXPORT
int ritual_get_9QCalendar12YearMonthDay3day(QCalendar::YearMonthDay *self) {
  return self->day;
}

//  writes the data member int QCalendar::YearMonthDay::day
extern "C" Q_DECL_EXPORT
void ritual_set_9QCalendar12YearMonthDay3day(
    QCalendar::YearMonthDay *self,
    int value) {
  self->day = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCalendar::YearMonthDay, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCalendar_YearMonthDay() {
  return new QMetaType(QMetaType::fromType<QCalendar::YearMonthDay>());
}
