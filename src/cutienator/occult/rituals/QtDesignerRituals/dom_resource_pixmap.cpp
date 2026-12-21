//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomResourcePixmap, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomResourcePixmap::DomResourcePixmap()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_pixmap_new() {
  return new DomResourcePixmap();
}

//  DomResourcePixmap::~DomResourcePixmap()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_delete(DomResourcePixmap *self) {
  delete self;
}

//  void DomResourcePixmap::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_read(
    DomResourcePixmap *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResourcePixmap::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_write(
    const DomResourcePixmap *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomResourcePixmap::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resource_pixmap_text(
    const DomResourcePixmap *self) {
  return new QString(self->text());
}

//  void DomResourcePixmap::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_setText(
    DomResourcePixmap *self,
    const QString *a) {
  self->setText(*a);
}

//  bool DomResourcePixmap::hasAttributeResource() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_pixmap_hasAttributeResource(
    const DomResourcePixmap *self) {
  return self->hasAttributeResource();
}

//  QString DomResourcePixmap::attributeResource() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resource_pixmap_attributeResource(
    const DomResourcePixmap *self) {
  return new QString(self->attributeResource());
}

//  void DomResourcePixmap::setAttributeResource(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_setAttributeResource(
    DomResourcePixmap *self,
    const QString *a) {
  self->setAttributeResource(*a);
}

//  void DomResourcePixmap::clearAttributeResource()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_clearAttributeResource(
    DomResourcePixmap *self) {
  self->clearAttributeResource();
}

//  bool DomResourcePixmap::hasAttributeAlias() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_pixmap_hasAttributeAlias(
    const DomResourcePixmap *self) {
  return self->hasAttributeAlias();
}

//  QString DomResourcePixmap::attributeAlias() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resource_pixmap_attributeAlias(
    const DomResourcePixmap *self) {
  return new QString(self->attributeAlias());
}

//  void DomResourcePixmap::setAttributeAlias(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_setAttributeAlias(
    DomResourcePixmap *self,
    const QString *a) {
  self->setAttributeAlias(*a);
}

//  void DomResourcePixmap::clearAttributeAlias()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_pixmap_clearAttributeAlias(
    DomResourcePixmap *self) {
  self->clearAttributeAlias();
}
