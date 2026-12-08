//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomHeader::DomHeader()
extern "C" Q_DECL_EXPORT
DomHeader *ritual_ZN9DomHeaderC1Ev() {
  return new DomHeader();
}

//  DomHeader::~DomHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomHeaderD1Ev(DomHeader *self) {
  delete self;
}

//  void DomHeader::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomHeader4readER16QXmlStreamReader(
    DomHeader *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomHeader::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9DomHeader5writeER16QXmlStreamWriterRK7QString(
    const DomHeader *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomHeader::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomHeader4textEv(const DomHeader *self) {
  return new QString(self->text());
}

//  void DomHeader::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomHeader7setTextERK7QString(
    DomHeader *self,
    const QString *s) {
  self->setText(*s);
}

//  bool DomHeader::hasAttributeLocation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomHeader20hasAttributeLocationEv(const DomHeader *self) {
  return self->hasAttributeLocation();
}

//  QString DomHeader::attributeLocation() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomHeader17attributeLocationEv(const DomHeader *self) {
  return new QString(self->attributeLocation());
}

//  void DomHeader::setAttributeLocation(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomHeader20setAttributeLocationERK7QString(
    DomHeader *self,
    const QString *a) {
  self->setAttributeLocation(*a);
}

//  void DomHeader::clearAttributeLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomHeader22clearAttributeLocationEv(DomHeader *self) {
  self->clearAttributeLocation();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomHeader::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomHeader6m_text(DomHeader *self) {
  return new QString(self->m_text);
}

//  writes the data member QString DomHeader::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_9DomHeader6m_text(DomHeader *self, const QString *value) {
  self->m_text = *value;
}

//  reads the data member QString DomHeader::m_attr_location
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomHeader15m_attr_location(DomHeader *self) {
  return new QString(self->m_attr_location);
}

//  writes the data member QString DomHeader::m_attr_location
extern "C" Q_DECL_EXPORT
void ritual_set_9DomHeader15m_attr_location(
    DomHeader *self,
    const QString *value) {
  self->m_attr_location = *value;
}

//  reads the data member bool DomHeader::m_has_attr_location
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomHeader19m_has_attr_location(DomHeader *self) {
  return self->m_has_attr_location;
}

//  writes the data member bool DomHeader::m_has_attr_location
extern "C" Q_DECL_EXPORT
void ritual_set_9DomHeader19m_has_attr_location(
    DomHeader *self,
    bool value) {
  self->m_has_attr_location = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomHeader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomHeader() {
  return new QMetaType(QMetaType::fromType<DomHeader>());
}
