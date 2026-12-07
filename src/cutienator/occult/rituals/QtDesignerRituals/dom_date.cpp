//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomDate::DomDate()
extern "C" Q_DECL_EXPORT
DomDate *ritual_ZN7DomDateC1Ev() {
  return new DomDate();
}

//  DomDate::~DomDate()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDateD1Ev(DomDate *self) {
  delete self;
}

//  void DomDate::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDate4readER16QXmlStreamReader(
    DomDate *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomDate::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7DomDate5writeER16QXmlStreamWriterRK7QString(
    const DomDate *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomDate::elementYear() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomDate11elementYearEv(const DomDate *self) {
  return self->elementYear();
}

//  void DomDate::setElementYear(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDate14setElementYearEi(DomDate *self, int a) {
  self->setElementYear(a);
}

//  bool DomDate::hasElementYear() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomDate14hasElementYearEv(const DomDate *self) {
  return self->hasElementYear();
}

//  void DomDate::clearElementYear()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDate16clearElementYearEv(DomDate *self) {
  self->clearElementYear();
}

//  int DomDate::elementMonth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomDate12elementMonthEv(const DomDate *self) {
  return self->elementMonth();
}

//  void DomDate::setElementMonth(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDate15setElementMonthEi(DomDate *self, int a) {
  self->setElementMonth(a);
}

//  bool DomDate::hasElementMonth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomDate15hasElementMonthEv(const DomDate *self) {
  return self->hasElementMonth();
}

//  void DomDate::clearElementMonth()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDate17clearElementMonthEv(DomDate *self) {
  self->clearElementMonth();
}

//  int DomDate::elementDay() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomDate10elementDayEv(const DomDate *self) {
  return self->elementDay();
}

//  void DomDate::setElementDay(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDate13setElementDayEi(DomDate *self, int a) {
  self->setElementDay(a);
}

//  bool DomDate::hasElementDay() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomDate13hasElementDayEv(const DomDate *self) {
  return self->hasElementDay();
}

//  void DomDate::clearElementDay()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomDate15clearElementDayEv(DomDate *self) {
  self->clearElementDay();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomDate::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_7DomDate10m_children(DomDate *self) {
  return self->m_children;
}

//  writes the data member uint DomDate::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_7DomDate10m_children(DomDate *self, uint value) {
  self->m_children = value;
}

//  reads the data member int DomDate::m_year
extern "C" Q_DECL_EXPORT
int ritual_get_7DomDate6m_year(DomDate *self) {
  return self->m_year;
}

//  writes the data member int DomDate::m_year
extern "C" Q_DECL_EXPORT
void ritual_set_7DomDate6m_year(DomDate *self, int value) {
  self->m_year = value;
}

//  reads the data member int DomDate::m_month
extern "C" Q_DECL_EXPORT
int ritual_get_7DomDate7m_month(DomDate *self) {
  return self->m_month;
}

//  writes the data member int DomDate::m_month
extern "C" Q_DECL_EXPORT
void ritual_set_7DomDate7m_month(DomDate *self, int value) {
  self->m_month = value;
}

//  reads the data member int DomDate::m_day
extern "C" Q_DECL_EXPORT
int ritual_get_7DomDate5m_day(DomDate *self) {
  return self->m_day;
}

//  writes the data member int DomDate::m_day
extern "C" Q_DECL_EXPORT
void ritual_set_7DomDate5m_day(DomDate *self, int value) {
  self->m_day = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomDate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomDate() {
  return new QMetaType(QMetaType::fromType<DomDate>());
}
