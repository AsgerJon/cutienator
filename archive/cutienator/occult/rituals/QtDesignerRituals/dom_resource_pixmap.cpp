//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomResourcePixmap::DomResourcePixmap()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN17DomResourcePixmapC1Ev() {
  return new DomResourcePixmap();
}

//  DomResourcePixmap::~DomResourcePixmap()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomResourcePixmapD1Ev(DomResourcePixmap *self) {
  delete self;
}

//  void DomResourcePixmap::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomResourcePixmap4readER16QXmlStreamReader(
    DomResourcePixmap *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResourcePixmap::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17DomResourcePixmap5writeER16QXmlStreamWriterRK7QString(
    const DomResourcePixmap *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomResourcePixmap::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17DomResourcePixmap4textEv(
    const DomResourcePixmap *self) {
  return new QString(self->text());
}

//  void DomResourcePixmap::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomResourcePixmap7setTextERK7QString(
    DomResourcePixmap *self,
    const QString *s) {
  self->setText(*s);
}

//  bool DomResourcePixmap::hasAttributeResource() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17DomResourcePixmap20hasAttributeResourceEv(
    const DomResourcePixmap *self) {
  return self->hasAttributeResource();
}

//  QString DomResourcePixmap::attributeResource() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17DomResourcePixmap17attributeResourceEv(
    const DomResourcePixmap *self) {
  return new QString(self->attributeResource());
}

//  void DomResourcePixmap::setAttributeResource(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomResourcePixmap20setAttributeResourceERK7QString(
    DomResourcePixmap *self,
    const QString *a) {
  self->setAttributeResource(*a);
}

//  void DomResourcePixmap::clearAttributeResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomResourcePixmap22clearAttributeResourceEv(
    DomResourcePixmap *self) {
  self->clearAttributeResource();
}

//  bool DomResourcePixmap::hasAttributeAlias() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17DomResourcePixmap17hasAttributeAliasEv(
    const DomResourcePixmap *self) {
  return self->hasAttributeAlias();
}

//  QString DomResourcePixmap::attributeAlias() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17DomResourcePixmap14attributeAliasEv(
    const DomResourcePixmap *self) {
  return new QString(self->attributeAlias());
}

//  void DomResourcePixmap::setAttributeAlias(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomResourcePixmap17setAttributeAliasERK7QString(
    DomResourcePixmap *self,
    const QString *a) {
  self->setAttributeAlias(*a);
}

//  void DomResourcePixmap::clearAttributeAlias()
extern "C" Q_DECL_EXPORT
void ritual_ZN17DomResourcePixmap19clearAttributeAliasEv(
    DomResourcePixmap *self) {
  self->clearAttributeAlias();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomResourcePixmap::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_17DomResourcePixmap6m_text(DomResourcePixmap *self) {
  return new QString(self->m_text);
}

//  writes the data member QString DomResourcePixmap::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_17DomResourcePixmap6m_text(
    DomResourcePixmap *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member QString DomResourcePixmap::m_attr_resource
extern "C" Q_DECL_EXPORT
QString *ritual_get_17DomResourcePixmap15m_attr_resource(
    DomResourcePixmap *self) {
  return new QString(self->m_attr_resource);
}

//  writes the data member QString DomResourcePixmap::m_attr_resource
extern "C" Q_DECL_EXPORT
void ritual_set_17DomResourcePixmap15m_attr_resource(
    DomResourcePixmap *self,
    const QString *value) {
  self->m_attr_resource = *value;
}

//  reads the data member bool DomResourcePixmap::m_has_attr_resource
extern "C" Q_DECL_EXPORT
bool ritual_get_17DomResourcePixmap19m_has_attr_resource(
    DomResourcePixmap *self) {
  return self->m_has_attr_resource;
}

//  writes the data member bool DomResourcePixmap::m_has_attr_resource
extern "C" Q_DECL_EXPORT
void ritual_set_17DomResourcePixmap19m_has_attr_resource(
    DomResourcePixmap *self,
    bool value) {
  self->m_has_attr_resource = value;
}

//  reads the data member QString DomResourcePixmap::m_attr_alias
extern "C" Q_DECL_EXPORT
QString *ritual_get_17DomResourcePixmap12m_attr_alias(
    DomResourcePixmap *self) {
  return new QString(self->m_attr_alias);
}

//  writes the data member QString DomResourcePixmap::m_attr_alias
extern "C" Q_DECL_EXPORT
void ritual_set_17DomResourcePixmap12m_attr_alias(
    DomResourcePixmap *self,
    const QString *value) {
  self->m_attr_alias = *value;
}

//  reads the data member bool DomResourcePixmap::m_has_attr_alias
extern "C" Q_DECL_EXPORT
bool ritual_get_17DomResourcePixmap16m_has_attr_alias(
    DomResourcePixmap *self) {
  return self->m_has_attr_alias;
}

//  writes the data member bool DomResourcePixmap::m_has_attr_alias
extern "C" Q_DECL_EXPORT
void ritual_set_17DomResourcePixmap16m_has_attr_alias(
    DomResourcePixmap *self,
    bool value) {
  self->m_has_attr_alias = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomResourcePixmap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomResourcePixmap() {
  return new QMetaType(QMetaType::fromType<DomResourcePixmap>());
}
