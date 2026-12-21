//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomResourceIcon, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomResourceIcon::DomResourceIcon()
extern "C" Q_DECL_EXPORT
DomResourceIcon *ritual_cute_dom_resource_icon_new() {
  return new DomResourceIcon();
}

//  DomResourceIcon::~DomResourceIcon()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_delete(DomResourceIcon *self) {
  delete self;
}

//  void DomResourceIcon::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_read(
    DomResourceIcon *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResourceIcon::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_write(
    const DomResourceIcon *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomResourceIcon::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resource_icon_text(const DomResourceIcon *self) {
  return new QString(self->text());
}

//  void DomResourceIcon::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setText(
    DomResourceIcon *self,
    const QString *a) {
  self->setText(*a);
}

//  bool DomResourceIcon::hasAttributeTheme() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasAttributeTheme(
    const DomResourceIcon *self) {
  return self->hasAttributeTheme();
}

//  QString DomResourceIcon::attributeTheme() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resource_icon_attributeTheme(
    const DomResourceIcon *self) {
  return new QString(self->attributeTheme());
}

//  void DomResourceIcon::setAttributeTheme(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setAttributeTheme(
    DomResourceIcon *self,
    const QString *a) {
  self->setAttributeTheme(*a);
}

//  void DomResourceIcon::clearAttributeTheme()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearAttributeTheme(
    DomResourceIcon *self) {
  self->clearAttributeTheme();
}

//  bool DomResourceIcon::hasAttributeResource() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasAttributeResource(
    const DomResourceIcon *self) {
  return self->hasAttributeResource();
}

//  QString DomResourceIcon::attributeResource() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resource_icon_attributeResource(
    const DomResourceIcon *self) {
  return new QString(self->attributeResource());
}

//  void DomResourceIcon::setAttributeResource(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setAttributeResource(
    DomResourceIcon *self,
    const QString *a) {
  self->setAttributeResource(*a);
}

//  void DomResourceIcon::clearAttributeResource()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearAttributeResource(
    DomResourceIcon *self) {
  self->clearAttributeResource();
}

//  DomResourcePixmap * DomResourceIcon::elementNormalOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementNormalOff(
    const DomResourceIcon *self) {
  return self->elementNormalOff();
}

//  DomResourcePixmap * DomResourceIcon::takeElementNormalOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementNormalOff(
    DomResourceIcon *self) {
  return self->takeElementNormalOff();
}

//  void DomResourceIcon::setElementNormalOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementNormalOff(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementNormalOff(a);
}

//  bool DomResourceIcon::hasElementNormalOff() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementNormalOff(
    const DomResourceIcon *self) {
  return self->hasElementNormalOff();
}

//  void DomResourceIcon::clearElementNormalOff()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementNormalOff(
    DomResourceIcon *self) {
  self->clearElementNormalOff();
}

//  DomResourcePixmap * DomResourceIcon::elementNormalOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementNormalOn(
    const DomResourceIcon *self) {
  return self->elementNormalOn();
}

//  DomResourcePixmap * DomResourceIcon::takeElementNormalOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementNormalOn(
    DomResourceIcon *self) {
  return self->takeElementNormalOn();
}

//  void DomResourceIcon::setElementNormalOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementNormalOn(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementNormalOn(a);
}

//  bool DomResourceIcon::hasElementNormalOn() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementNormalOn(
    const DomResourceIcon *self) {
  return self->hasElementNormalOn();
}

//  void DomResourceIcon::clearElementNormalOn()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementNormalOn(
    DomResourceIcon *self) {
  self->clearElementNormalOn();
}

//  DomResourcePixmap * DomResourceIcon::elementDisabledOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementDisabledOff(
    const DomResourceIcon *self) {
  return self->elementDisabledOff();
}

//  DomResourcePixmap * DomResourceIcon::takeElementDisabledOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementDisabledOff(
    DomResourceIcon *self) {
  return self->takeElementDisabledOff();
}

//  void DomResourceIcon::setElementDisabledOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementDisabledOff(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementDisabledOff(a);
}

//  bool DomResourceIcon::hasElementDisabledOff() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementDisabledOff(
    const DomResourceIcon *self) {
  return self->hasElementDisabledOff();
}

//  void DomResourceIcon::clearElementDisabledOff()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementDisabledOff(
    DomResourceIcon *self) {
  self->clearElementDisabledOff();
}

//  DomResourcePixmap * DomResourceIcon::elementDisabledOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementDisabledOn(
    const DomResourceIcon *self) {
  return self->elementDisabledOn();
}

//  DomResourcePixmap * DomResourceIcon::takeElementDisabledOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementDisabledOn(
    DomResourceIcon *self) {
  return self->takeElementDisabledOn();
}

//  void DomResourceIcon::setElementDisabledOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementDisabledOn(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementDisabledOn(a);
}

//  bool DomResourceIcon::hasElementDisabledOn() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementDisabledOn(
    const DomResourceIcon *self) {
  return self->hasElementDisabledOn();
}

//  void DomResourceIcon::clearElementDisabledOn()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementDisabledOn(
    DomResourceIcon *self) {
  self->clearElementDisabledOn();
}

//  DomResourcePixmap * DomResourceIcon::elementActiveOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementActiveOff(
    const DomResourceIcon *self) {
  return self->elementActiveOff();
}

//  DomResourcePixmap * DomResourceIcon::takeElementActiveOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementActiveOff(
    DomResourceIcon *self) {
  return self->takeElementActiveOff();
}

//  void DomResourceIcon::setElementActiveOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementActiveOff(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementActiveOff(a);
}

//  bool DomResourceIcon::hasElementActiveOff() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementActiveOff(
    const DomResourceIcon *self) {
  return self->hasElementActiveOff();
}

//  void DomResourceIcon::clearElementActiveOff()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementActiveOff(
    DomResourceIcon *self) {
  self->clearElementActiveOff();
}

//  DomResourcePixmap * DomResourceIcon::elementActiveOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementActiveOn(
    const DomResourceIcon *self) {
  return self->elementActiveOn();
}

//  DomResourcePixmap * DomResourceIcon::takeElementActiveOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementActiveOn(
    DomResourceIcon *self) {
  return self->takeElementActiveOn();
}

//  void DomResourceIcon::setElementActiveOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementActiveOn(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementActiveOn(a);
}

//  bool DomResourceIcon::hasElementActiveOn() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementActiveOn(
    const DomResourceIcon *self) {
  return self->hasElementActiveOn();
}

//  void DomResourceIcon::clearElementActiveOn()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementActiveOn(
    DomResourceIcon *self) {
  self->clearElementActiveOn();
}

//  DomResourcePixmap * DomResourceIcon::elementSelectedOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementSelectedOff(
    const DomResourceIcon *self) {
  return self->elementSelectedOff();
}

//  DomResourcePixmap * DomResourceIcon::takeElementSelectedOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementSelectedOff(
    DomResourceIcon *self) {
  return self->takeElementSelectedOff();
}

//  void DomResourceIcon::setElementSelectedOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementSelectedOff(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementSelectedOff(a);
}

//  bool DomResourceIcon::hasElementSelectedOff() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementSelectedOff(
    const DomResourceIcon *self) {
  return self->hasElementSelectedOff();
}

//  void DomResourceIcon::clearElementSelectedOff()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementSelectedOff(
    DomResourceIcon *self) {
  self->clearElementSelectedOff();
}

//  DomResourcePixmap * DomResourceIcon::elementSelectedOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_elementSelectedOn(
    const DomResourceIcon *self) {
  return self->elementSelectedOn();
}

//  DomResourcePixmap * DomResourceIcon::takeElementSelectedOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_cute_dom_resource_icon_takeElementSelectedOn(
    DomResourceIcon *self) {
  return self->takeElementSelectedOn();
}

//  void DomResourceIcon::setElementSelectedOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_setElementSelectedOn(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementSelectedOn(a);
}

//  bool DomResourceIcon::hasElementSelectedOn() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resource_icon_hasElementSelectedOn(
    const DomResourceIcon *self) {
  return self->hasElementSelectedOn();
}

//  void DomResourceIcon::clearElementSelectedOn()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resource_icon_clearElementSelectedOn(
    DomResourceIcon *self) {
  self->clearElementSelectedOn();
}
