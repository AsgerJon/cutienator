//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  DomSpacer::DomSpacer()
extern "C" Q_DECL_EXPORT
DomSpacer *ritual_ZN9DomSpacerC1Ev() {
  return new DomSpacer();
}

//  DomSpacer::~DomSpacer()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomSpacerD1Ev(DomSpacer *self) {
  delete self;
}

//  void DomSpacer::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomSpacer4readER16QXmlStreamReader(
    DomSpacer *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSpacer::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9DomSpacer5writeER16QXmlStreamWriterRK7QString(
    const DomSpacer *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomSpacer::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomSpacer16hasAttributeNameEv(const DomSpacer *self) {
  return self->hasAttributeName();
}

//  QString DomSpacer::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomSpacer13attributeNameEv(const DomSpacer *self) {
  return new QString(self->attributeName());
}

//  void DomSpacer::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomSpacer16setAttributeNameERK7QString(
    DomSpacer *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomSpacer::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomSpacer18clearAttributeNameEv(DomSpacer *self) {
  self->clearAttributeName();
}

//  QList<DomProperty *> DomSpacer::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK9DomSpacer15elementPropertyEv(
    const DomSpacer *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomSpacer::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomSpacer18setElementPropertyERK5QListIP11DomPropertyE(
    DomSpacer *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomSpacer::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomSpacer11m_attr_name(DomSpacer *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomSpacer::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_9DomSpacer11m_attr_name(
    DomSpacer *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomSpacer::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomSpacer15m_has_attr_name(DomSpacer *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomSpacer::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_9DomSpacer15m_has_attr_name(DomSpacer *self, bool value) {
  self->m_has_attr_name = value;
}

//  reads the data member uint DomSpacer::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_9DomSpacer10m_children(DomSpacer *self) {
  return self->m_children;
}

//  writes the data member uint DomSpacer::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_9DomSpacer10m_children(DomSpacer *self, uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomProperty *> DomSpacer::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_9DomSpacer10m_property(DomSpacer *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomSpacer::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_9DomSpacer10m_property(
    DomSpacer *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomSpacer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomSpacer() {
  return new QMetaType(QMetaType::fromType<DomSpacer>());
}
