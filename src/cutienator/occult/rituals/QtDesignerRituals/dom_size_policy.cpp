//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomSizePolicy::DomSizePolicy()
extern "C" Q_DECL_EXPORT
DomSizePolicy *ritual_ZN13DomSizePolicyC1Ev() {
  return new DomSizePolicy();
}

//  DomSizePolicy::~DomSizePolicy()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicyD1Ev(DomSizePolicy *self) {
  delete self;
}

//  void DomSizePolicy::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy4readER16QXmlStreamReader(
    DomSizePolicy *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSizePolicy::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13DomSizePolicy5writeER16QXmlStreamWriterRK7QString(
    const DomSizePolicy *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomSizePolicy::hasAttributeHSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13DomSizePolicy21hasAttributeHSizeTypeEv(
    const DomSizePolicy *self) {
  return self->hasAttributeHSizeType();
}

//  QString DomSizePolicy::attributeHSizeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13DomSizePolicy18attributeHSizeTypeEv(
    const DomSizePolicy *self) {
  return new QString(self->attributeHSizeType());
}

//  void DomSizePolicy::setAttributeHSizeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy21setAttributeHSizeTypeERK7QString(
    DomSizePolicy *self,
    const QString *a) {
  self->setAttributeHSizeType(*a);
}

//  void DomSizePolicy::clearAttributeHSizeType()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy23clearAttributeHSizeTypeEv(
    DomSizePolicy *self) {
  self->clearAttributeHSizeType();
}

//  bool DomSizePolicy::hasAttributeVSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13DomSizePolicy21hasAttributeVSizeTypeEv(
    const DomSizePolicy *self) {
  return self->hasAttributeVSizeType();
}

//  QString DomSizePolicy::attributeVSizeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13DomSizePolicy18attributeVSizeTypeEv(
    const DomSizePolicy *self) {
  return new QString(self->attributeVSizeType());
}

//  void DomSizePolicy::setAttributeVSizeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy21setAttributeVSizeTypeERK7QString(
    DomSizePolicy *self,
    const QString *a) {
  self->setAttributeVSizeType(*a);
}

//  void DomSizePolicy::clearAttributeVSizeType()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy23clearAttributeVSizeTypeEv(
    DomSizePolicy *self) {
  self->clearAttributeVSizeType();
}

//  int DomSizePolicy::elementHSizeType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DomSizePolicy16elementHSizeTypeEv(
    const DomSizePolicy *self) {
  return self->elementHSizeType();
}

//  void DomSizePolicy::setElementHSizeType(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy19setElementHSizeTypeEi(
    DomSizePolicy *self,
    int a) {
  self->setElementHSizeType(a);
}

//  bool DomSizePolicy::hasElementHSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13DomSizePolicy19hasElementHSizeTypeEv(
    const DomSizePolicy *self) {
  return self->hasElementHSizeType();
}

//  void DomSizePolicy::clearElementHSizeType()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy21clearElementHSizeTypeEv(DomSizePolicy *self) {
  self->clearElementHSizeType();
}

//  int DomSizePolicy::elementVSizeType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DomSizePolicy16elementVSizeTypeEv(
    const DomSizePolicy *self) {
  return self->elementVSizeType();
}

//  void DomSizePolicy::setElementVSizeType(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy19setElementVSizeTypeEi(
    DomSizePolicy *self,
    int a) {
  self->setElementVSizeType(a);
}

//  bool DomSizePolicy::hasElementVSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13DomSizePolicy19hasElementVSizeTypeEv(
    const DomSizePolicy *self) {
  return self->hasElementVSizeType();
}

//  void DomSizePolicy::clearElementVSizeType()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy21clearElementVSizeTypeEv(DomSizePolicy *self) {
  self->clearElementVSizeType();
}

//  int DomSizePolicy::elementHorStretch() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DomSizePolicy17elementHorStretchEv(
    const DomSizePolicy *self) {
  return self->elementHorStretch();
}

//  void DomSizePolicy::setElementHorStretch(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy20setElementHorStretchEi(
    DomSizePolicy *self,
    int a) {
  self->setElementHorStretch(a);
}

//  bool DomSizePolicy::hasElementHorStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13DomSizePolicy20hasElementHorStretchEv(
    const DomSizePolicy *self) {
  return self->hasElementHorStretch();
}

//  void DomSizePolicy::clearElementHorStretch()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy22clearElementHorStretchEv(
    DomSizePolicy *self) {
  self->clearElementHorStretch();
}

//  int DomSizePolicy::elementVerStretch() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13DomSizePolicy17elementVerStretchEv(
    const DomSizePolicy *self) {
  return self->elementVerStretch();
}

//  void DomSizePolicy::setElementVerStretch(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy20setElementVerStretchEi(
    DomSizePolicy *self,
    int a) {
  self->setElementVerStretch(a);
}

//  bool DomSizePolicy::hasElementVerStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13DomSizePolicy20hasElementVerStretchEv(
    const DomSizePolicy *self) {
  return self->hasElementVerStretch();
}

//  void DomSizePolicy::clearElementVerStretch()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomSizePolicy22clearElementVerStretchEv(
    DomSizePolicy *self) {
  self->clearElementVerStretch();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomSizePolicy::m_attr_hSizeType
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DomSizePolicy16m_attr_hSizeType(DomSizePolicy *self) {
  return new QString(self->m_attr_hSizeType);
}

//  writes the data member QString DomSizePolicy::m_attr_hSizeType
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy16m_attr_hSizeType(
    DomSizePolicy *self,
    const QString *value) {
  self->m_attr_hSizeType = *value;
}

//  reads the data member bool DomSizePolicy::m_has_attr_hSizeType
extern "C" Q_DECL_EXPORT
bool ritual_get_13DomSizePolicy20m_has_attr_hSizeType(DomSizePolicy *self) {
  return self->m_has_attr_hSizeType;
}

//  writes the data member bool DomSizePolicy::m_has_attr_hSizeType
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy20m_has_attr_hSizeType(
    DomSizePolicy *self,
    bool value) {
  self->m_has_attr_hSizeType = value;
}

//  reads the data member QString DomSizePolicy::m_attr_vSizeType
extern "C" Q_DECL_EXPORT
QString *ritual_get_13DomSizePolicy16m_attr_vSizeType(DomSizePolicy *self) {
  return new QString(self->m_attr_vSizeType);
}

//  writes the data member QString DomSizePolicy::m_attr_vSizeType
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy16m_attr_vSizeType(
    DomSizePolicy *self,
    const QString *value) {
  self->m_attr_vSizeType = *value;
}

//  reads the data member bool DomSizePolicy::m_has_attr_vSizeType
extern "C" Q_DECL_EXPORT
bool ritual_get_13DomSizePolicy20m_has_attr_vSizeType(DomSizePolicy *self) {
  return self->m_has_attr_vSizeType;
}

//  writes the data member bool DomSizePolicy::m_has_attr_vSizeType
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy20m_has_attr_vSizeType(
    DomSizePolicy *self,
    bool value) {
  self->m_has_attr_vSizeType = value;
}

//  reads the data member uint DomSizePolicy::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_13DomSizePolicy10m_children(DomSizePolicy *self) {
  return self->m_children;
}

//  writes the data member uint DomSizePolicy::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy10m_children(
    DomSizePolicy *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member int DomSizePolicy::m_hSizeType
extern "C" Q_DECL_EXPORT
int ritual_get_13DomSizePolicy11m_hSizeType(DomSizePolicy *self) {
  return self->m_hSizeType;
}

//  writes the data member int DomSizePolicy::m_hSizeType
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy11m_hSizeType(
    DomSizePolicy *self,
    int value) {
  self->m_hSizeType = value;
}

//  reads the data member int DomSizePolicy::m_vSizeType
extern "C" Q_DECL_EXPORT
int ritual_get_13DomSizePolicy11m_vSizeType(DomSizePolicy *self) {
  return self->m_vSizeType;
}

//  writes the data member int DomSizePolicy::m_vSizeType
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy11m_vSizeType(
    DomSizePolicy *self,
    int value) {
  self->m_vSizeType = value;
}

//  reads the data member int DomSizePolicy::m_horStretch
extern "C" Q_DECL_EXPORT
int ritual_get_13DomSizePolicy12m_horStretch(DomSizePolicy *self) {
  return self->m_horStretch;
}

//  writes the data member int DomSizePolicy::m_horStretch
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy12m_horStretch(
    DomSizePolicy *self,
    int value) {
  self->m_horStretch = value;
}

//  reads the data member int DomSizePolicy::m_verStretch
extern "C" Q_DECL_EXPORT
int ritual_get_13DomSizePolicy12m_verStretch(DomSizePolicy *self) {
  return self->m_verStretch;
}

//  writes the data member int DomSizePolicy::m_verStretch
extern "C" Q_DECL_EXPORT
void ritual_set_13DomSizePolicy12m_verStretch(
    DomSizePolicy *self,
    int value) {
  self->m_verStretch = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomSizePolicy, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomSizePolicy() {
  return new QMetaType(QMetaType::fromType<DomSizePolicy>());
}
