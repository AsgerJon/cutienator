//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomBrush, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomBrush::DomBrush()
extern "C" Q_DECL_EXPORT
DomBrush *ritual_cute_dom_brush_new() {
  return new DomBrush();
}

//  DomBrush::~DomBrush()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_delete(DomBrush *self) {
  delete self;
}

//  void DomBrush::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_read(DomBrush *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomBrush::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_write(
    const DomBrush *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomBrush::hasAttributeBrushStyle() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_brush_hasAttributeBrushStyle(const DomBrush *self) {
  return self->hasAttributeBrushStyle();
}

//  QString DomBrush::attributeBrushStyle() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_brush_attributeBrushStyle(const DomBrush *self) {
  return new QString(self->attributeBrushStyle());
}

//  void DomBrush::setAttributeBrushStyle(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_setAttributeBrushStyle(
    DomBrush *self,
    const QString *a) {
  self->setAttributeBrushStyle(*a);
}

//  void DomBrush::clearAttributeBrushStyle()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_clearAttributeBrushStyle(DomBrush *self) {
  self->clearAttributeBrushStyle();
}

//  Kind DomBrush::kind() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_brush_kind(const DomBrush *self) {
  return int(self->kind());
}

//  DomColor * DomBrush::elementColor() const
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_brush_elementColor(const DomBrush *self) {
  return self->elementColor();
}

//  DomColor * DomBrush::takeElementColor()
extern "C" Q_DECL_EXPORT
DomColor *ritual_cute_dom_brush_takeElementColor(DomBrush *self) {
  return self->takeElementColor();
}

//  void DomBrush::setElementColor(DomColor *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_setElementColor(DomBrush *self, DomColor *a) {
  self->setElementColor(a);
}

//  DomProperty * DomBrush::elementTexture() const
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_brush_elementTexture(const DomBrush *self) {
  return self->elementTexture();
}

//  DomProperty * DomBrush::takeElementTexture()
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_brush_takeElementTexture(DomBrush *self) {
  return self->takeElementTexture();
}

//  void DomBrush::setElementTexture(DomProperty *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_setElementTexture(
    DomBrush *self,
    DomProperty *a) {
  self->setElementTexture(a);
}

//  DomGradient * DomBrush::elementGradient() const
extern "C" Q_DECL_EXPORT
DomGradient *ritual_cute_dom_brush_elementGradient(const DomBrush *self) {
  return self->elementGradient();
}

//  DomGradient * DomBrush::takeElementGradient()
extern "C" Q_DECL_EXPORT
DomGradient *ritual_cute_dom_brush_takeElementGradient(DomBrush *self) {
  return self->takeElementGradient();
}

//  void DomBrush::setElementGradient(DomGradient *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_brush_setElementGradient(
    DomBrush *self,
    DomGradient *a) {
  self->setElementGradient(a);
}
