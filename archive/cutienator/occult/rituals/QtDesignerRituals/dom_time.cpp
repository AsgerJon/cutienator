//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomTime::DomTime()
extern "C" Q_DECL_EXPORT
DomTime *ritual_ZN7DomTimeC1Ev() {
  return new DomTime();
}

//  DomTime::~DomTime()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTimeD1Ev(DomTime *self) {
  delete self;
}

//  void DomTime::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTime4readER16QXmlStreamReader(
    DomTime *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomTime::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7DomTime5writeER16QXmlStreamWriterRK7QString(
    const DomTime *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomTime::elementHour() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomTime11elementHourEv(const DomTime *self) {
  return self->elementHour();
}

//  void DomTime::setElementHour(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTime14setElementHourEi(DomTime *self, int a) {
  self->setElementHour(a);
}

//  bool DomTime::hasElementHour() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomTime14hasElementHourEv(const DomTime *self) {
  return self->hasElementHour();
}

//  void DomTime::clearElementHour()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTime16clearElementHourEv(DomTime *self) {
  self->clearElementHour();
}

//  int DomTime::elementMinute() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomTime13elementMinuteEv(const DomTime *self) {
  return self->elementMinute();
}

//  void DomTime::setElementMinute(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTime16setElementMinuteEi(DomTime *self, int a) {
  self->setElementMinute(a);
}

//  bool DomTime::hasElementMinute() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomTime16hasElementMinuteEv(const DomTime *self) {
  return self->hasElementMinute();
}

//  void DomTime::clearElementMinute()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTime18clearElementMinuteEv(DomTime *self) {
  self->clearElementMinute();
}

//  int DomTime::elementSecond() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomTime13elementSecondEv(const DomTime *self) {
  return self->elementSecond();
}

//  void DomTime::setElementSecond(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTime16setElementSecondEi(DomTime *self, int a) {
  self->setElementSecond(a);
}

//  bool DomTime::hasElementSecond() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomTime16hasElementSecondEv(const DomTime *self) {
  return self->hasElementSecond();
}

//  void DomTime::clearElementSecond()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomTime18clearElementSecondEv(DomTime *self) {
  self->clearElementSecond();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomTime::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_7DomTime10m_children(DomTime *self) {
  return self->m_children;
}

//  writes the data member uint DomTime::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_7DomTime10m_children(DomTime *self, uint value) {
  self->m_children = value;
}

//  reads the data member int DomTime::m_hour
extern "C" Q_DECL_EXPORT
int ritual_get_7DomTime6m_hour(DomTime *self) {
  return self->m_hour;
}

//  writes the data member int DomTime::m_hour
extern "C" Q_DECL_EXPORT
void ritual_set_7DomTime6m_hour(DomTime *self, int value) {
  self->m_hour = value;
}

//  reads the data member int DomTime::m_minute
extern "C" Q_DECL_EXPORT
int ritual_get_7DomTime8m_minute(DomTime *self) {
  return self->m_minute;
}

//  writes the data member int DomTime::m_minute
extern "C" Q_DECL_EXPORT
void ritual_set_7DomTime8m_minute(DomTime *self, int value) {
  self->m_minute = value;
}

//  reads the data member int DomTime::m_second
extern "C" Q_DECL_EXPORT
int ritual_get_7DomTime8m_second(DomTime *self) {
  return self->m_second;
}

//  writes the data member int DomTime::m_second
extern "C" Q_DECL_EXPORT
void ritual_set_7DomTime8m_second(DomTime *self, int value) {
  self->m_second = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomTime, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomTime() {
  return new QMetaType(QMetaType::fromType<DomTime>());
}
