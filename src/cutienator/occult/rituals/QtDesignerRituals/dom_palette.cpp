//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomPalette, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomPalette::DomPalette()
extern "C" Q_DECL_EXPORT
DomPalette *ritual_cute_dom_palette_new() {
  return new DomPalette();
}

//  DomPalette::~DomPalette()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_delete(DomPalette *self) {
  delete self;
}

//  void DomPalette::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_read(
    DomPalette *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPalette::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_write(
    const DomPalette *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  DomColorGroup * DomPalette::elementActive() const
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_cute_dom_palette_elementActive(
    const DomPalette *self) {
  return self->elementActive();
}

//  DomColorGroup * DomPalette::takeElementActive()
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_cute_dom_palette_takeElementActive(DomPalette *self) {
  return self->takeElementActive();
}

//  void DomPalette::setElementActive(DomColorGroup *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_setElementActive(
    DomPalette *self,
    DomColorGroup *a) {
  self->setElementActive(a);
}

//  bool DomPalette::hasElementActive() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_palette_hasElementActive(const DomPalette *self) {
  return self->hasElementActive();
}

//  void DomPalette::clearElementActive()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_clearElementActive(DomPalette *self) {
  self->clearElementActive();
}

//  DomColorGroup * DomPalette::elementInactive() const
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_cute_dom_palette_elementInactive(
    const DomPalette *self) {
  return self->elementInactive();
}

//  DomColorGroup * DomPalette::takeElementInactive()
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_cute_dom_palette_takeElementInactive(
    DomPalette *self) {
  return self->takeElementInactive();
}

//  void DomPalette::setElementInactive(DomColorGroup *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_setElementInactive(
    DomPalette *self,
    DomColorGroup *a) {
  self->setElementInactive(a);
}

//  bool DomPalette::hasElementInactive() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_palette_hasElementInactive(const DomPalette *self) {
  return self->hasElementInactive();
}

//  void DomPalette::clearElementInactive()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_clearElementInactive(DomPalette *self) {
  self->clearElementInactive();
}

//  DomColorGroup * DomPalette::elementDisabled() const
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_cute_dom_palette_elementDisabled(
    const DomPalette *self) {
  return self->elementDisabled();
}

//  DomColorGroup * DomPalette::takeElementDisabled()
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_cute_dom_palette_takeElementDisabled(
    DomPalette *self) {
  return self->takeElementDisabled();
}

//  void DomPalette::setElementDisabled(DomColorGroup *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_setElementDisabled(
    DomPalette *self,
    DomColorGroup *a) {
  self->setElementDisabled(a);
}

//  bool DomPalette::hasElementDisabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_palette_hasElementDisabled(const DomPalette *self) {
  return self->hasElementDisabled();
}

//  void DomPalette::clearElementDisabled()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_palette_clearElementDisabled(DomPalette *self) {
  self->clearElementDisabled();
}
