//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomResource, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomResource::DomResource()
extern "C" Q_DECL_EXPORT
DomResource *ritual_cute_dom_resource_new() {
  return new DomResource();
}

//  DomResource::~DomResource()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_delete(DomResource *self) {
  delete self;
}

//  void DomResource::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_read(
    DomResource *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResource::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_write(
    const DomResource *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomResource::hasAttributeLocation() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_hasAttributeLocation(const DomResource *self) {
  return self->hasAttributeLocation();
}

//  QString DomResource::attributeLocation() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resource_attributeLocation(
    const DomResource *self) {
  return new QString(self->attributeLocation());
}

//  void DomResource::setAttributeLocation(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_setAttributeLocation(
    DomResource *self,
    const QString *a) {
  self->setAttributeLocation(*a);
}

//  void DomResource::clearAttributeLocation()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_clearAttributeLocation(DomResource *self) {
  self->clearAttributeLocation();
}
