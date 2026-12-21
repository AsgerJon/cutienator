//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomLayoutFunction, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomLayoutFunction::DomLayoutFunction()
extern "C" Q_DECL_EXPORT
DomLayoutFunction *ritual_cute_dom_layout_function_new() {
  return new DomLayoutFunction();
}

//  DomLayoutFunction::~DomLayoutFunction()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_function_delete(DomLayoutFunction *self) {
  delete self;
}

//  void DomLayoutFunction::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_function_read(
    DomLayoutFunction *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLayoutFunction::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_function_write(
    const DomLayoutFunction *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLayoutFunction::hasAttributeSpacing() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_function_hasAttributeSpacing(
    const DomLayoutFunction *self) {
  return self->hasAttributeSpacing();
}

//  QString DomLayoutFunction::attributeSpacing() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_function_attributeSpacing(
    const DomLayoutFunction *self) {
  return new QString(self->attributeSpacing());
}

//  void DomLayoutFunction::setAttributeSpacing(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_function_setAttributeSpacing(
    DomLayoutFunction *self,
    const QString *a) {
  self->setAttributeSpacing(*a);
}

//  void DomLayoutFunction::clearAttributeSpacing()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_function_clearAttributeSpacing(
    DomLayoutFunction *self) {
  self->clearAttributeSpacing();
}

//  bool DomLayoutFunction::hasAttributeMargin() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_function_hasAttributeMargin(
    const DomLayoutFunction *self) {
  return self->hasAttributeMargin();
}

//  QString DomLayoutFunction::attributeMargin() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_function_attributeMargin(
    const DomLayoutFunction *self) {
  return new QString(self->attributeMargin());
}

//  void DomLayoutFunction::setAttributeMargin(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_function_setAttributeMargin(
    DomLayoutFunction *self,
    const QString *a) {
  self->setAttributeMargin(*a);
}

//  void DomLayoutFunction::clearAttributeMargin()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_function_clearAttributeMargin(
    DomLayoutFunction *self) {
  self->clearAttributeMargin();
}
