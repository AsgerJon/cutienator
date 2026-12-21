//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomColorRole, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomColorRole::DomColorRole()
extern "C" Q_DECL_EXPORT
DomColorRole *ritual_cute_dom_color_role_new() {
  return new DomColorRole();
}

//  DomColorRole::~DomColorRole()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_role_delete(DomColorRole *self) {
  delete self;
}

//  void DomColorRole::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_role_read(
    DomColorRole *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomColorRole::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_role_write(
    const DomColorRole *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomColorRole::hasAttributeRole() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_color_role_hasAttributeRole(const DomColorRole *self) {
  return self->hasAttributeRole();
}

//  QString DomColorRole::attributeRole() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_color_role_attributeRole(const DomColorRole *self) {
  return new QString(self->attributeRole());
}

//  void DomColorRole::setAttributeRole(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_role_setAttributeRole(
    DomColorRole *self,
    const QString *a) {
  self->setAttributeRole(*a);
}

//  void DomColorRole::clearAttributeRole()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_role_clearAttributeRole(DomColorRole *self) {
  self->clearAttributeRole();
}

//  DomBrush * DomColorRole::elementBrush() const
extern "C" Q_DECL_EXPORT
DomBrush *ritual_cute_dom_color_role_elementBrush(const DomColorRole *self) {
  return self->elementBrush();
}

//  DomBrush * DomColorRole::takeElementBrush()
extern "C" Q_DECL_EXPORT
DomBrush *ritual_cute_dom_color_role_takeElementBrush(DomColorRole *self) {
  return self->takeElementBrush();
}

//  void DomColorRole::setElementBrush(DomBrush *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_role_setElementBrush(
    DomColorRole *self,
    DomBrush *a) {
  self->setElementBrush(a);
}

//  bool DomColorRole::hasElementBrush() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_color_role_hasElementBrush(const DomColorRole *self) {
  return self->hasElementBrush();
}

//  void DomColorRole::clearElementBrush()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_color_role_clearElementBrush(DomColorRole *self) {
  self->clearElementBrush();
}
