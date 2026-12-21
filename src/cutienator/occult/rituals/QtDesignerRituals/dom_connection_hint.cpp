//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomConnectionHint, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomConnectionHint::DomConnectionHint()
extern "C" Q_DECL_EXPORT
DomConnectionHint *ritual_cute_dom_connection_hint_new() {
  return new DomConnectionHint();
}

//  DomConnectionHint::~DomConnectionHint()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_delete(DomConnectionHint *self) {
  delete self;
}

//  void DomConnectionHint::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_read(
    DomConnectionHint *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomConnectionHint::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_write(
    const DomConnectionHint *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomConnectionHint::hasAttributeType() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hint_hasAttributeType(
    const DomConnectionHint *self) {
  return self->hasAttributeType();
}

//  QString DomConnectionHint::attributeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_connection_hint_attributeType(
    const DomConnectionHint *self) {
  return new QString(self->attributeType());
}

//  void DomConnectionHint::setAttributeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_setAttributeType(
    DomConnectionHint *self,
    const QString *a) {
  self->setAttributeType(*a);
}

//  void DomConnectionHint::clearAttributeType()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_clearAttributeType(
    DomConnectionHint *self) {
  self->clearAttributeType();
}

//  int DomConnectionHint::elementX() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_connection_hint_elementX(const DomConnectionHint *self) {
  return self->elementX();
}

//  void DomConnectionHint::setElementX(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_setElementX(
    DomConnectionHint *self,
    int a) {
  self->setElementX(a);
}

//  bool DomConnectionHint::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hint_hasElementX(
    const DomConnectionHint *self) {
  return self->hasElementX();
}

//  void DomConnectionHint::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_clearElementX(DomConnectionHint *self) {
  self->clearElementX();
}

//  int DomConnectionHint::elementY() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_connection_hint_elementY(const DomConnectionHint *self) {
  return self->elementY();
}

//  void DomConnectionHint::setElementY(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_setElementY(
    DomConnectionHint *self,
    int a) {
  self->setElementY(a);
}

//  bool DomConnectionHint::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hint_hasElementY(
    const DomConnectionHint *self) {
  return self->hasElementY();
}

//  void DomConnectionHint::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_hint_clearElementY(DomConnectionHint *self) {
  self->clearElementY();
}
