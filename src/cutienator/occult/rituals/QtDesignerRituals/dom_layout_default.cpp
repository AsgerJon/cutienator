//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomLayoutDefault::DomLayoutDefault()
extern "C" Q_DECL_EXPORT
DomLayoutDefault *ritual_ZN16DomLayoutDefaultC1Ev() {
  return new DomLayoutDefault();
}

//  DomLayoutDefault::~DomLayoutDefault()
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomLayoutDefaultD1Ev(DomLayoutDefault *self) {
  delete self;
}

//  void DomLayoutDefault::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomLayoutDefault4readER16QXmlStreamReader(
    DomLayoutDefault *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLayoutDefault::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16DomLayoutDefault5writeER16QXmlStreamWriterRK7QString(
    const DomLayoutDefault *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLayoutDefault::hasAttributeSpacing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16DomLayoutDefault19hasAttributeSpacingEv(
    const DomLayoutDefault *self) {
  return self->hasAttributeSpacing();
}

//  int DomLayoutDefault::attributeSpacing() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16DomLayoutDefault16attributeSpacingEv(
    const DomLayoutDefault *self) {
  return self->attributeSpacing();
}

//  void DomLayoutDefault::setAttributeSpacing(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomLayoutDefault19setAttributeSpacingEi(
    DomLayoutDefault *self,
    int a) {
  self->setAttributeSpacing(a);
}

//  void DomLayoutDefault::clearAttributeSpacing()
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomLayoutDefault21clearAttributeSpacingEv(
    DomLayoutDefault *self) {
  self->clearAttributeSpacing();
}

//  bool DomLayoutDefault::hasAttributeMargin() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16DomLayoutDefault18hasAttributeMarginEv(
    const DomLayoutDefault *self) {
  return self->hasAttributeMargin();
}

//  int DomLayoutDefault::attributeMargin() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16DomLayoutDefault15attributeMarginEv(
    const DomLayoutDefault *self) {
  return self->attributeMargin();
}

//  void DomLayoutDefault::setAttributeMargin(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomLayoutDefault18setAttributeMarginEi(
    DomLayoutDefault *self,
    int a) {
  self->setAttributeMargin(a);
}

//  void DomLayoutDefault::clearAttributeMargin()
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomLayoutDefault20clearAttributeMarginEv(
    DomLayoutDefault *self) {
  self->clearAttributeMargin();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int DomLayoutDefault::m_attr_spacing
extern "C" Q_DECL_EXPORT
int ritual_get_16DomLayoutDefault14m_attr_spacing(DomLayoutDefault *self) {
  return self->m_attr_spacing;
}

//  writes the data member int DomLayoutDefault::m_attr_spacing
extern "C" Q_DECL_EXPORT
void ritual_set_16DomLayoutDefault14m_attr_spacing(
    DomLayoutDefault *self,
    int value) {
  self->m_attr_spacing = value;
}

//  reads the data member bool DomLayoutDefault::m_has_attr_spacing
extern "C" Q_DECL_EXPORT
bool ritual_get_16DomLayoutDefault18m_has_attr_spacing(
    DomLayoutDefault *self) {
  return self->m_has_attr_spacing;
}

//  writes the data member bool DomLayoutDefault::m_has_attr_spacing
extern "C" Q_DECL_EXPORT
void ritual_set_16DomLayoutDefault18m_has_attr_spacing(
    DomLayoutDefault *self,
    bool value) {
  self->m_has_attr_spacing = value;
}

//  reads the data member int DomLayoutDefault::m_attr_margin
extern "C" Q_DECL_EXPORT
int ritual_get_16DomLayoutDefault13m_attr_margin(DomLayoutDefault *self) {
  return self->m_attr_margin;
}

//  writes the data member int DomLayoutDefault::m_attr_margin
extern "C" Q_DECL_EXPORT
void ritual_set_16DomLayoutDefault13m_attr_margin(
    DomLayoutDefault *self,
    int value) {
  self->m_attr_margin = value;
}

//  reads the data member bool DomLayoutDefault::m_has_attr_margin
extern "C" Q_DECL_EXPORT
bool ritual_get_16DomLayoutDefault17m_has_attr_margin(
    DomLayoutDefault *self) {
  return self->m_has_attr_margin;
}

//  writes the data member bool DomLayoutDefault::m_has_attr_margin
extern "C" Q_DECL_EXPORT
void ritual_set_16DomLayoutDefault17m_has_attr_margin(
    DomLayoutDefault *self,
    bool value) {
  self->m_has_attr_margin = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomLayoutDefault, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomLayoutDefault() {
  return new QMetaType(QMetaType::fromType<DomLayoutDefault>());
}
