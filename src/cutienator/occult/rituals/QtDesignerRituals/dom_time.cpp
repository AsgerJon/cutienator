//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomTime, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomTime::DomTime()
extern "C" Q_DECL_EXPORT
DomTime *ritual_cute_dom_time_new() {
  return new DomTime();
}

//  DomTime::~DomTime()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_delete(DomTime *self) {
  delete self;
}

//  void DomTime::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_read(DomTime *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomTime::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_write(
    const DomTime *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomTime::elementHour() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_time_elementHour(const DomTime *self) {
  return self->elementHour();
}

//  void DomTime::setElementHour(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_setElementHour(DomTime *self, int a) {
  self->setElementHour(a);
}

//  bool DomTime::hasElementHour() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_time_hasElementHour(const DomTime *self) {
  return self->hasElementHour();
}

//  void DomTime::clearElementHour()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_clearElementHour(DomTime *self) {
  self->clearElementHour();
}

//  int DomTime::elementMinute() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_time_elementMinute(const DomTime *self) {
  return self->elementMinute();
}

//  void DomTime::setElementMinute(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_setElementMinute(DomTime *self, int a) {
  self->setElementMinute(a);
}

//  bool DomTime::hasElementMinute() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_time_hasElementMinute(const DomTime *self) {
  return self->hasElementMinute();
}

//  void DomTime::clearElementMinute()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_clearElementMinute(DomTime *self) {
  self->clearElementMinute();
}

//  int DomTime::elementSecond() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_time_elementSecond(const DomTime *self) {
  return self->elementSecond();
}

//  void DomTime::setElementSecond(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_setElementSecond(DomTime *self, int a) {
  self->setElementSecond(a);
}

//  bool DomTime::hasElementSecond() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_time_hasElementSecond(const DomTime *self) {
  return self->hasElementSecond();
}

//  void DomTime::clearElementSecond()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_time_clearElementSecond(DomTime *self) {
  self->clearElementSecond();
}
