//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomBrush::DomBrush()
extern "C" Q_DECL_EXPORT
DomBrush *ritual_ZN8DomBrushC1Ev() {
  return new DomBrush();
}

//  DomBrush::~DomBrush()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrushD1Ev(DomBrush *self) {
  delete self;
}

//  void DomBrush::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrush4readER16QXmlStreamReader(
    DomBrush *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomBrush::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8DomBrush5writeER16QXmlStreamWriterRK7QString(
    const DomBrush *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomBrush::hasAttributeBrushStyle() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8DomBrush22hasAttributeBrushStyleEv(const DomBrush *self) {
  return self->hasAttributeBrushStyle();
}

//  QString DomBrush::attributeBrushStyle() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8DomBrush19attributeBrushStyleEv(const DomBrush *self) {
  return new QString(self->attributeBrushStyle());
}

//  void DomBrush::setAttributeBrushStyle(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrush22setAttributeBrushStyleERK7QString(
    DomBrush *self,
    const QString *a) {
  self->setAttributeBrushStyle(*a);
}

//  void DomBrush::clearAttributeBrushStyle()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrush24clearAttributeBrushStyleEv(DomBrush *self) {
  self->clearAttributeBrushStyle();
}

//  Kind DomBrush::kind() const
extern "C" Q_DECL_EXPORT
DomBrush::Kind ritual_ZNK8DomBrush4kindEv(const DomBrush *self) {
  return self->kind();
}

//  DomColor *DomBrush::elementColor() const
extern "C" Q_DECL_EXPORT
DomColor *ritual_ZNK8DomBrush12elementColorEv(const DomBrush *self) {
  return self->elementColor();
}

//  DomColor *DomBrush::takeElementColor()
extern "C" Q_DECL_EXPORT
DomColor *ritual_ZN8DomBrush16takeElementColorEv(DomBrush *self) {
  return self->takeElementColor();
}

//  void DomBrush::setElementColor(DomColor *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrush15setElementColorEP8DomColor(
    DomBrush *self,
    DomColor *a) {
  self->setElementColor(a);
}

//  DomProperty *DomBrush::elementTexture() const
extern "C" Q_DECL_EXPORT
DomProperty *ritual_ZNK8DomBrush14elementTextureEv(const DomBrush *self) {
  return self->elementTexture();
}

//  DomProperty *DomBrush::takeElementTexture()
extern "C" Q_DECL_EXPORT
DomProperty *ritual_ZN8DomBrush18takeElementTextureEv(DomBrush *self) {
  return self->takeElementTexture();
}

//  void DomBrush::setElementTexture(DomProperty *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrush17setElementTextureEP11DomProperty(
    DomBrush *self,
    DomProperty *a) {
  self->setElementTexture(a);
}

//  DomGradient *DomBrush::elementGradient() const
extern "C" Q_DECL_EXPORT
DomGradient *ritual_ZNK8DomBrush15elementGradientEv(const DomBrush *self) {
  return self->elementGradient();
}

//  DomGradient *DomBrush::takeElementGradient()
extern "C" Q_DECL_EXPORT
DomGradient *ritual_ZN8DomBrush19takeElementGradientEv(DomBrush *self) {
  return self->takeElementGradient();
}

//  void DomBrush::setElementGradient(DomGradient *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrush18setElementGradientEP11DomGradient(
    DomBrush *self,
    DomGradient *a) {
  self->setElementGradient(a);
}

//  void DomBrush::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomBrush5clearEv(DomBrush *self) {
  self->clear();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomBrush::m_attr_brushStyle
extern "C" Q_DECL_EXPORT
QString *ritual_get_8DomBrush17m_attr_brushStyle(DomBrush *self) {
  return new QString(self->m_attr_brushStyle);
}

//  writes the data member QString DomBrush::m_attr_brushStyle
extern "C" Q_DECL_EXPORT
void ritual_set_8DomBrush17m_attr_brushStyle(
    DomBrush *self,
    const QString *value) {
  self->m_attr_brushStyle = *value;
}

//  reads the data member bool DomBrush::m_has_attr_brushStyle
extern "C" Q_DECL_EXPORT
bool ritual_get_8DomBrush21m_has_attr_brushStyle(DomBrush *self) {
  return self->m_has_attr_brushStyle;
}

//  writes the data member bool DomBrush::m_has_attr_brushStyle
extern "C" Q_DECL_EXPORT
void ritual_set_8DomBrush21m_has_attr_brushStyle(
    DomBrush *self,
    bool value) {
  self->m_has_attr_brushStyle = value;
}

//  reads the data member Kind DomBrush::m_kind
extern "C" Q_DECL_EXPORT
DomBrush::Kind ritual_get_8DomBrush6m_kind(DomBrush *self) {
  return self->m_kind;
}

//  writes the data member Kind DomBrush::m_kind
extern "C" Q_DECL_EXPORT
void ritual_set_8DomBrush6m_kind(DomBrush *self, DomBrush::Kind value) {
  self->m_kind = value;
}

//  reads the data member DomColor * DomBrush::m_color
extern "C" Q_DECL_EXPORT
DomColor *ritual_get_8DomBrush7m_color(DomBrush *self) {
  return self->m_color;
}

//  writes the data member DomColor * DomBrush::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_8DomBrush7m_color(DomBrush *self, DomColor *value) {
  self->m_color = value;
}

//  reads the data member DomProperty * DomBrush::m_texture
extern "C" Q_DECL_EXPORT
DomProperty *ritual_get_8DomBrush9m_texture(DomBrush *self) {
  return self->m_texture;
}

//  writes the data member DomProperty * DomBrush::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_8DomBrush9m_texture(DomBrush *self, DomProperty *value) {
  self->m_texture = value;
}

//  reads the data member DomGradient * DomBrush::m_gradient
extern "C" Q_DECL_EXPORT
DomGradient *ritual_get_8DomBrush10m_gradient(DomBrush *self) {
  return self->m_gradient;
}

//  writes the data member DomGradient * DomBrush::m_gradient
extern "C" Q_DECL_EXPORT
void ritual_set_8DomBrush10m_gradient(DomBrush *self, DomGradient *value) {
  self->m_gradient = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomBrush, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomBrush() {
  return new QMetaType(QMetaType::fromType<DomBrush>());
}
