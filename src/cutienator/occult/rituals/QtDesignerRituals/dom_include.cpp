//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomInclude, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomInclude::DomInclude()
extern "C" Q_DECL_EXPORT
DomInclude *ritual_cute_dom_include_new() {
  return new DomInclude();
}

//  DomInclude::~DomInclude()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_delete(DomInclude *self) {
  delete self;
}

//  void DomInclude::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_read(
    DomInclude *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomInclude::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_write(
    const DomInclude *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomInclude::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_include_text(const DomInclude *self) {
  return new QString(self->text());
}

//  void DomInclude::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_setText(DomInclude *self, const QString *a) {
  self->setText(*a);
}

//  bool DomInclude::hasAttributeLocation() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_include_hasAttributeLocation(const DomInclude *self) {
  return self->hasAttributeLocation();
}

//  QString DomInclude::attributeLocation() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_include_attributeLocation(const DomInclude *self) {
  return new QString(self->attributeLocation());
}

//  void DomInclude::setAttributeLocation(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_setAttributeLocation(
    DomInclude *self,
    const QString *a) {
  self->setAttributeLocation(*a);
}

//  void DomInclude::clearAttributeLocation()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_clearAttributeLocation(DomInclude *self) {
  self->clearAttributeLocation();
}

//  bool DomInclude::hasAttributeImpldecl() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_include_hasAttributeImpldecl(const DomInclude *self) {
  return self->hasAttributeImpldecl();
}

//  QString DomInclude::attributeImpldecl() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_include_attributeImpldecl(const DomInclude *self) {
  return new QString(self->attributeImpldecl());
}

//  void DomInclude::setAttributeImpldecl(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_setAttributeImpldecl(
    DomInclude *self,
    const QString *a) {
  self->setAttributeImpldecl(*a);
}

//  void DomInclude::clearAttributeImpldecl()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_include_clearAttributeImpldecl(DomInclude *self) {
  self->clearAttributeImpldecl();
}
