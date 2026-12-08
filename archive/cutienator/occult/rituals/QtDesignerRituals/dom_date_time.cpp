//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomDateTime::DomDateTime()
extern "C" Q_DECL_EXPORT
DomDateTime *ritual_ZN11DomDateTimeC1Ev() {
  return new DomDateTime();
}

//  DomDateTime::~DomDateTime()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTimeD1Ev(DomDateTime *self) {
  delete self;
}

//  void DomDateTime::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime4readER16QXmlStreamReader(
    DomDateTime *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomDateTime::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11DomDateTime5writeER16QXmlStreamWriterRK7QString(
    const DomDateTime *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomDateTime::elementHour() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11DomDateTime11elementHourEv(const DomDateTime *self) {
  return self->elementHour();
}

//  void DomDateTime::setElementHour(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime14setElementHourEi(DomDateTime *self, int a) {
  self->setElementHour(a);
}

//  bool DomDateTime::hasElementHour() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11DomDateTime14hasElementHourEv(const DomDateTime *self) {
  return self->hasElementHour();
}

//  void DomDateTime::clearElementHour()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime16clearElementHourEv(DomDateTime *self) {
  self->clearElementHour();
}

//  int DomDateTime::elementMinute() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11DomDateTime13elementMinuteEv(const DomDateTime *self) {
  return self->elementMinute();
}

//  void DomDateTime::setElementMinute(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime16setElementMinuteEi(DomDateTime *self, int a) {
  self->setElementMinute(a);
}

//  bool DomDateTime::hasElementMinute() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11DomDateTime16hasElementMinuteEv(const DomDateTime *self) {
  return self->hasElementMinute();
}

//  void DomDateTime::clearElementMinute()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime18clearElementMinuteEv(DomDateTime *self) {
  self->clearElementMinute();
}

//  int DomDateTime::elementSecond() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11DomDateTime13elementSecondEv(const DomDateTime *self) {
  return self->elementSecond();
}

//  void DomDateTime::setElementSecond(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime16setElementSecondEi(DomDateTime *self, int a) {
  self->setElementSecond(a);
}

//  bool DomDateTime::hasElementSecond() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11DomDateTime16hasElementSecondEv(const DomDateTime *self) {
  return self->hasElementSecond();
}

//  void DomDateTime::clearElementSecond()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime18clearElementSecondEv(DomDateTime *self) {
  self->clearElementSecond();
}

//  int DomDateTime::elementYear() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11DomDateTime11elementYearEv(const DomDateTime *self) {
  return self->elementYear();
}

//  void DomDateTime::setElementYear(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime14setElementYearEi(DomDateTime *self, int a) {
  self->setElementYear(a);
}

//  bool DomDateTime::hasElementYear() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11DomDateTime14hasElementYearEv(const DomDateTime *self) {
  return self->hasElementYear();
}

//  void DomDateTime::clearElementYear()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime16clearElementYearEv(DomDateTime *self) {
  self->clearElementYear();
}

//  int DomDateTime::elementMonth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11DomDateTime12elementMonthEv(const DomDateTime *self) {
  return self->elementMonth();
}

//  void DomDateTime::setElementMonth(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime15setElementMonthEi(DomDateTime *self, int a) {
  self->setElementMonth(a);
}

//  bool DomDateTime::hasElementMonth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11DomDateTime15hasElementMonthEv(const DomDateTime *self) {
  return self->hasElementMonth();
}

//  void DomDateTime::clearElementMonth()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime17clearElementMonthEv(DomDateTime *self) {
  self->clearElementMonth();
}

//  int DomDateTime::elementDay() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11DomDateTime10elementDayEv(const DomDateTime *self) {
  return self->elementDay();
}

//  void DomDateTime::setElementDay(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime13setElementDayEi(DomDateTime *self, int a) {
  self->setElementDay(a);
}

//  bool DomDateTime::hasElementDay() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11DomDateTime13hasElementDayEv(const DomDateTime *self) {
  return self->hasElementDay();
}

//  void DomDateTime::clearElementDay()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomDateTime15clearElementDayEv(DomDateTime *self) {
  self->clearElementDay();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomDateTime::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_11DomDateTime10m_children(DomDateTime *self) {
  return self->m_children;
}

//  writes the data member uint DomDateTime::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_11DomDateTime10m_children(DomDateTime *self, uint value) {
  self->m_children = value;
}

//  reads the data member int DomDateTime::m_hour
extern "C" Q_DECL_EXPORT
int ritual_get_11DomDateTime6m_hour(DomDateTime *self) {
  return self->m_hour;
}

//  writes the data member int DomDateTime::m_hour
extern "C" Q_DECL_EXPORT
void ritual_set_11DomDateTime6m_hour(DomDateTime *self, int value) {
  self->m_hour = value;
}

//  reads the data member int DomDateTime::m_minute
extern "C" Q_DECL_EXPORT
int ritual_get_11DomDateTime8m_minute(DomDateTime *self) {
  return self->m_minute;
}

//  writes the data member int DomDateTime::m_minute
extern "C" Q_DECL_EXPORT
void ritual_set_11DomDateTime8m_minute(DomDateTime *self, int value) {
  self->m_minute = value;
}

//  reads the data member int DomDateTime::m_second
extern "C" Q_DECL_EXPORT
int ritual_get_11DomDateTime8m_second(DomDateTime *self) {
  return self->m_second;
}

//  writes the data member int DomDateTime::m_second
extern "C" Q_DECL_EXPORT
void ritual_set_11DomDateTime8m_second(DomDateTime *self, int value) {
  self->m_second = value;
}

//  reads the data member int DomDateTime::m_year
extern "C" Q_DECL_EXPORT
int ritual_get_11DomDateTime6m_year(DomDateTime *self) {
  return self->m_year;
}

//  writes the data member int DomDateTime::m_year
extern "C" Q_DECL_EXPORT
void ritual_set_11DomDateTime6m_year(DomDateTime *self, int value) {
  self->m_year = value;
}

//  reads the data member int DomDateTime::m_month
extern "C" Q_DECL_EXPORT
int ritual_get_11DomDateTime7m_month(DomDateTime *self) {
  return self->m_month;
}

//  writes the data member int DomDateTime::m_month
extern "C" Q_DECL_EXPORT
void ritual_set_11DomDateTime7m_month(DomDateTime *self, int value) {
  self->m_month = value;
}

//  reads the data member int DomDateTime::m_day
extern "C" Q_DECL_EXPORT
int ritual_get_11DomDateTime5m_day(DomDateTime *self) {
  return self->m_day;
}

//  writes the data member int DomDateTime::m_day
extern "C" Q_DECL_EXPORT
void ritual_set_11DomDateTime5m_day(DomDateTime *self, int value) {
  self->m_day = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomDateTime, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomDateTime() {
  return new QMetaType(QMetaType::fromType<DomDateTime>());
}
