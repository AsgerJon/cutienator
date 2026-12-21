//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomDateTime, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomDateTime::DomDateTime()
extern "C" Q_DECL_EXPORT
DomDateTime *ritual_cute_dom_date_time_new() {
  return new DomDateTime();
}

//  DomDateTime::~DomDateTime()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_delete(DomDateTime *self) {
  delete self;
}

//  void DomDateTime::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_read(
    DomDateTime *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomDateTime::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_write(
    const DomDateTime *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomDateTime::elementHour() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_time_elementHour(const DomDateTime *self) {
  return self->elementHour();
}

//  void DomDateTime::setElementHour(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_setElementHour(DomDateTime *self, int a) {
  self->setElementHour(a);
}

//  bool DomDateTime::hasElementHour() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_time_hasElementHour(const DomDateTime *self) {
  return self->hasElementHour();
}

//  void DomDateTime::clearElementHour()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_clearElementHour(DomDateTime *self) {
  self->clearElementHour();
}

//  int DomDateTime::elementMinute() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_time_elementMinute(const DomDateTime *self) {
  return self->elementMinute();
}

//  void DomDateTime::setElementMinute(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_setElementMinute(DomDateTime *self, int a) {
  self->setElementMinute(a);
}

//  bool DomDateTime::hasElementMinute() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_time_hasElementMinute(const DomDateTime *self) {
  return self->hasElementMinute();
}

//  void DomDateTime::clearElementMinute()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_clearElementMinute(DomDateTime *self) {
  self->clearElementMinute();
}

//  int DomDateTime::elementSecond() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_time_elementSecond(const DomDateTime *self) {
  return self->elementSecond();
}

//  void DomDateTime::setElementSecond(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_setElementSecond(DomDateTime *self, int a) {
  self->setElementSecond(a);
}

//  bool DomDateTime::hasElementSecond() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_time_hasElementSecond(const DomDateTime *self) {
  return self->hasElementSecond();
}

//  void DomDateTime::clearElementSecond()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_clearElementSecond(DomDateTime *self) {
  self->clearElementSecond();
}

//  int DomDateTime::elementYear() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_time_elementYear(const DomDateTime *self) {
  return self->elementYear();
}

//  void DomDateTime::setElementYear(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_setElementYear(DomDateTime *self, int a) {
  self->setElementYear(a);
}

//  bool DomDateTime::hasElementYear() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_time_hasElementYear(const DomDateTime *self) {
  return self->hasElementYear();
}

//  void DomDateTime::clearElementYear()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_clearElementYear(DomDateTime *self) {
  self->clearElementYear();
}

//  int DomDateTime::elementMonth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_time_elementMonth(const DomDateTime *self) {
  return self->elementMonth();
}

//  void DomDateTime::setElementMonth(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_setElementMonth(DomDateTime *self, int a) {
  self->setElementMonth(a);
}

//  bool DomDateTime::hasElementMonth() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_time_hasElementMonth(const DomDateTime *self) {
  return self->hasElementMonth();
}

//  void DomDateTime::clearElementMonth()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_clearElementMonth(DomDateTime *self) {
  self->clearElementMonth();
}

//  int DomDateTime::elementDay() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_time_elementDay(const DomDateTime *self) {
  return self->elementDay();
}

//  void DomDateTime::setElementDay(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_setElementDay(DomDateTime *self, int a) {
  self->setElementDay(a);
}

//  bool DomDateTime::hasElementDay() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_time_hasElementDay(const DomDateTime *self) {
  return self->hasElementDay();
}

//  void DomDateTime::clearElementDay()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_time_clearElementDay(DomDateTime *self) {
  self->clearElementDay();
}
