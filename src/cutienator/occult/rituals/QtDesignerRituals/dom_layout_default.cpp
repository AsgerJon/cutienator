//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomLayoutDefault, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomLayoutDefault::DomLayoutDefault()
extern "C" Q_DECL_EXPORT
DomLayoutDefault *ritual_cute_dom_layout_default_new() {
  return new DomLayoutDefault();
}

//  DomLayoutDefault::~DomLayoutDefault()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_default_delete(DomLayoutDefault *self) {
  delete self;
}

//  void DomLayoutDefault::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_default_read(
    DomLayoutDefault *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLayoutDefault::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_default_write(
    const DomLayoutDefault *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLayoutDefault::hasAttributeSpacing() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_default_hasAttributeSpacing(
    const DomLayoutDefault *self) {
  return self->hasAttributeSpacing();
}

//  int DomLayoutDefault::attributeSpacing() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_default_attributeSpacing(
    const DomLayoutDefault *self) {
  return self->attributeSpacing();
}

//  void DomLayoutDefault::setAttributeSpacing(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_default_setAttributeSpacing(
    DomLayoutDefault *self,
    int a) {
  self->setAttributeSpacing(a);
}

//  void DomLayoutDefault::clearAttributeSpacing()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_default_clearAttributeSpacing(
    DomLayoutDefault *self) {
  self->clearAttributeSpacing();
}

//  bool DomLayoutDefault::hasAttributeMargin() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_default_hasAttributeMargin(
    const DomLayoutDefault *self) {
  return self->hasAttributeMargin();
}

//  int DomLayoutDefault::attributeMargin() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_default_attributeMargin(
    const DomLayoutDefault *self) {
  return self->attributeMargin();
}

//  void DomLayoutDefault::setAttributeMargin(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_default_setAttributeMargin(
    DomLayoutDefault *self,
    int a) {
  self->setAttributeMargin(a);
}

//  void DomLayoutDefault::clearAttributeMargin()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_default_clearAttributeMargin(
    DomLayoutDefault *self) {
  self->clearAttributeMargin();
}
