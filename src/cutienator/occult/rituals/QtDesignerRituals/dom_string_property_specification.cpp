//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomStringPropertySpecification, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomStringPropertySpecification::DomStringPropertySpecification()
extern "C" Q_DECL_EXPORT
DomStringPropertySpecification *ritual_cute_dom_string_property_specification_new() {
  return new DomStringPropertySpecification();
}

//  DomStringPropertySpecification::~DomStringPropertySpecification()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_delete(
    DomStringPropertySpecification *self) {
  delete self;
}

//  void DomStringPropertySpecification::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_read(
    DomStringPropertySpecification *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomStringPropertySpecification::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_write(
    const DomStringPropertySpecification *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomStringPropertySpecification::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_property_specification_hasAttributeName(
    const DomStringPropertySpecification *self) {
  return self->hasAttributeName();
}

//  QString DomStringPropertySpecification::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_property_specification_attributeName(
    const DomStringPropertySpecification *self) {
  return new QString(self->attributeName());
}

//  void DomStringPropertySpecification::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_setAttributeName(
    DomStringPropertySpecification *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomStringPropertySpecification::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_clearAttributeName(
    DomStringPropertySpecification *self) {
  self->clearAttributeName();
}

//  bool DomStringPropertySpecification::hasAttributeType() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_property_specification_hasAttributeType(
    const DomStringPropertySpecification *self) {
  return self->hasAttributeType();
}

//  QString DomStringPropertySpecification::attributeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_property_specification_attributeType(
    const DomStringPropertySpecification *self) {
  return new QString(self->attributeType());
}

//  void DomStringPropertySpecification::setAttributeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_setAttributeType(
    DomStringPropertySpecification *self,
    const QString *a) {
  self->setAttributeType(*a);
}

//  void DomStringPropertySpecification::clearAttributeType()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_clearAttributeType(
    DomStringPropertySpecification *self) {
  self->clearAttributeType();
}

//  bool DomStringPropertySpecification::hasAttributeNotr() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_property_specification_hasAttributeNotr(
    const DomStringPropertySpecification *self) {
  return self->hasAttributeNotr();
}

//  QString DomStringPropertySpecification::attributeNotr() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_property_specification_attributeNotr(
    const DomStringPropertySpecification *self) {
  return new QString(self->attributeNotr());
}

//  void DomStringPropertySpecification::setAttributeNotr(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_setAttributeNotr(
    DomStringPropertySpecification *self,
    const QString *a) {
  self->setAttributeNotr(*a);
}

//  void DomStringPropertySpecification::clearAttributeNotr()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_property_specification_clearAttributeNotr(
    DomStringPropertySpecification *self) {
  self->clearAttributeNotr();
}
