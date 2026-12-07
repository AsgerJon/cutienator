//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomLayoutFunction::DomLayoutFunction()
extern "C" Q_DECL_EXPORT
DomLayoutFunction *ritual_ZN17DomLayoutFunctionC1Ev() {
  return new DomLayoutFunction();
}

//  DomLayoutFunction::~DomLayoutFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomLayoutFunctionD1Ev(DomLayoutFunction *self) {
  delete self;
}

//  void DomLayoutFunction::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomLayoutFunction4readER16QXmlStreamReader(
    DomLayoutFunction *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLayoutFunction::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17DomLayoutFunction5writeER16QXmlStreamWriterRK7QString(
    const DomLayoutFunction *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLayoutFunction::hasAttributeSpacing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17DomLayoutFunction19hasAttributeSpacingEv(
    const DomLayoutFunction *self) {
  return self->hasAttributeSpacing();
}

//  QString DomLayoutFunction::attributeSpacing() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17DomLayoutFunction16attributeSpacingEv(
    const DomLayoutFunction *self) {
  return new QString(self->attributeSpacing());
}

//  void DomLayoutFunction::setAttributeSpacing(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomLayoutFunction19setAttributeSpacingERK7QString(
    DomLayoutFunction *self,
    const QString *a) {
  self->setAttributeSpacing(*a);
}

//  void DomLayoutFunction::clearAttributeSpacing()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomLayoutFunction21clearAttributeSpacingEv(
    DomLayoutFunction *self) {
  self->clearAttributeSpacing();
}

//  bool DomLayoutFunction::hasAttributeMargin() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17DomLayoutFunction18hasAttributeMarginEv(
    const DomLayoutFunction *self) {
  return self->hasAttributeMargin();
}

//  QString DomLayoutFunction::attributeMargin() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17DomLayoutFunction15attributeMarginEv(
    const DomLayoutFunction *self) {
  return new QString(self->attributeMargin());
}

//  void DomLayoutFunction::setAttributeMargin(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomLayoutFunction18setAttributeMarginERK7QString(
    DomLayoutFunction *self,
    const QString *a) {
  self->setAttributeMargin(*a);
}

//  void DomLayoutFunction::clearAttributeMargin()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomLayoutFunction20clearAttributeMarginEv(
    DomLayoutFunction *self) {
  self->clearAttributeMargin();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomLayoutFunction::m_attr_spacing
extern "C" Q_DECL_EXPORT
QString *ritual_get_17DomLayoutFunction14m_attr_spacing(
    DomLayoutFunction *self) {
  return new QString(self->m_attr_spacing);
}

//  writes the data member QString DomLayoutFunction::m_attr_spacing
extern "C" Q_DECL_EXPORT
void ritual_set_17DomLayoutFunction14m_attr_spacing(
    DomLayoutFunction *self,
    const QString *value) {
  self->m_attr_spacing = *value;
}

//  reads the data member bool DomLayoutFunction::m_has_attr_spacing
extern "C" Q_DECL_EXPORT
bool ritual_get_17DomLayoutFunction18m_has_attr_spacing(
    DomLayoutFunction *self) {
  return self->m_has_attr_spacing;
}

//  writes the data member bool DomLayoutFunction::m_has_attr_spacing
extern "C" Q_DECL_EXPORT
void ritual_set_17DomLayoutFunction18m_has_attr_spacing(
    DomLayoutFunction *self,
    bool value) {
  self->m_has_attr_spacing = value;
}

//  reads the data member QString DomLayoutFunction::m_attr_margin
extern "C" Q_DECL_EXPORT
QString *ritual_get_17DomLayoutFunction13m_attr_margin(
    DomLayoutFunction *self) {
  return new QString(self->m_attr_margin);
}

//  writes the data member QString DomLayoutFunction::m_attr_margin
extern "C" Q_DECL_EXPORT
void ritual_set_17DomLayoutFunction13m_attr_margin(
    DomLayoutFunction *self,
    const QString *value) {
  self->m_attr_margin = *value;
}

//  reads the data member bool DomLayoutFunction::m_has_attr_margin
extern "C" Q_DECL_EXPORT
bool ritual_get_17DomLayoutFunction17m_has_attr_margin(
    DomLayoutFunction *self) {
  return self->m_has_attr_margin;
}

//  writes the data member bool DomLayoutFunction::m_has_attr_margin
extern "C" Q_DECL_EXPORT
void ritual_set_17DomLayoutFunction17m_has_attr_margin(
    DomLayoutFunction *self,
    bool value) {
  self->m_has_attr_margin = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomLayoutFunction, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomLayoutFunction() {
  return new QMetaType(QMetaType::fromType<DomLayoutFunction>());
}
