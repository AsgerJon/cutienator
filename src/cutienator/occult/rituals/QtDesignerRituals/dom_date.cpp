//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomDate, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomDate::DomDate()
extern "C" Q_DECL_EXPORT
DomDate *ritual_cute_dom_date_new() {
  return new DomDate();
}

//  DomDate::~DomDate()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_delete(DomDate *self) {
  delete self;
}

//  void DomDate::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_read(DomDate *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomDate::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_write(
    const DomDate *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomDate::elementYear() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_elementYear(const DomDate *self) {
  return self->elementYear();
}

//  void DomDate::setElementYear(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_setElementYear(DomDate *self, int a) {
  self->setElementYear(a);
}

//  bool DomDate::hasElementYear() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_hasElementYear(const DomDate *self) {
  return self->hasElementYear();
}

//  void DomDate::clearElementYear()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_clearElementYear(DomDate *self) {
  self->clearElementYear();
}

//  int DomDate::elementMonth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_elementMonth(const DomDate *self) {
  return self->elementMonth();
}

//  void DomDate::setElementMonth(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_setElementMonth(DomDate *self, int a) {
  self->setElementMonth(a);
}

//  bool DomDate::hasElementMonth() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_hasElementMonth(const DomDate *self) {
  return self->hasElementMonth();
}

//  void DomDate::clearElementMonth()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_clearElementMonth(DomDate *self) {
  self->clearElementMonth();
}

//  int DomDate::elementDay() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_date_elementDay(const DomDate *self) {
  return self->elementDay();
}

//  void DomDate::setElementDay(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_setElementDay(DomDate *self, int a) {
  self->setElementDay(a);
}

//  bool DomDate::hasElementDay() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_date_hasElementDay(const DomDate *self) {
  return self->hasElementDay();
}

//  void DomDate::clearElementDay()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_date_clearElementDay(DomDate *self) {
  self->clearElementDay();
}
