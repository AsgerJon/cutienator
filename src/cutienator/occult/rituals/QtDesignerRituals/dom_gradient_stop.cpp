//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomGradientStop, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomGradientStop::DomGradientStop()
extern "C" Q_DECL_EXPORT
DomGradientStop *ritual_cute_dom_gradient_stop_new() {
  return new DomGradientStop();
}

//  DomGradientStop::~DomGradientStop()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_gradient_stop_delete(DomGradientStop *self) {
  delete self;
}

//  void DomGradientStop::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_gradient_stop_read(
    DomGradientStop *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomGradientStop::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_gradient_stop_write(
    const DomGradientStop *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomGradientStop::hasAttributePosition() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_gradient_stop_hasAttributePosition(
    const DomGradientStop *self) {
  return self->hasAttributePosition();
}

//  double DomGradientStop::attributePosition() const
extern "C" Q_DECL_EXPORT
double ritual_cute_dom_gradient_stop_attributePosition(
    const DomGradientStop *self) {
  return self->attributePosition();
}

//  void DomGradientStop::setAttributePosition(double a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_gradient_stop_setAttributePosition(
    DomGradientStop *self,
    double a) {
  self->setAttributePosition(a);
}

//  void DomGradientStop::clearAttributePosition()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_gradient_stop_clearAttributePosition(
    DomGradientStop *self) {
  self->clearAttributePosition();
}

//  DomColor * DomGradientStop::elementColor() const
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_gradient_stop_elementColor(
    const DomGradientStop *self) {
  return self->elementColor();
}

//  DomColor * DomGradientStop::takeElementColor()
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_gradient_stop_takeElementColor(
    DomGradientStop *self) {
  return self->takeElementColor();
}

//  void DomGradientStop::setElementColor(DomColor *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_gradient_stop_setElementColor(
    DomGradientStop *self,
    DomColor *a) {
  self->setElementColor(a);
}

//  bool DomGradientStop::hasElementColor() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_gradient_stop_hasElementColor(
    const DomGradientStop *self) {
  return self->hasElementColor();
}

//  void DomGradientStop::clearElementColor()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_gradient_stop_clearElementColor(DomGradientStop *self) {
  self->clearElementColor();
}
