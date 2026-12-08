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

//  DomResource::DomResource()
extern "C" Q_DECL_EXPORT
DomResource *ritual_ZN11DomResourceC1Ev() {
  return new DomResource();
}

//  DomResource::~DomResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomResourceD1Ev(DomResource *self) {
  delete self;
}

//  void DomResource::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomResource4readER16QXmlStreamReader(
    DomResource *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResource::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11DomResource5writeER16QXmlStreamWriterRK7QString(
    const DomResource *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomResource::hasAttributeLocation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11DomResource20hasAttributeLocationEv(
    const DomResource *self) {
  return self->hasAttributeLocation();
}

//  QString DomResource::attributeLocation() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11DomResource17attributeLocationEv(
    const DomResource *self) {
  return new QString(self->attributeLocation());
}

//  void DomResource::setAttributeLocation(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomResource20setAttributeLocationERK7QString(
    DomResource *self,
    const QString *a) {
  self->setAttributeLocation(*a);
}

//  void DomResource::clearAttributeLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomResource22clearAttributeLocationEv(DomResource *self) {
  self->clearAttributeLocation();
}

//  QList<DomResource *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomResource *> *ritual_list_make_DomResource_ptr() {
  return new QList<DomResource *>();
}

//  void QList<DomResource *>::append(const DomResource * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomResource_ptr(
    QList<DomResource *> *self,
    DomResource *element) {
  self->append(element);
}

//  qsizetype QList<DomResource *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomResource_ptr(
    const QList<DomResource *> *self) {
  return self->size();
}

//  const DomResource * &QList<DomResource *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomResource *ritual_list_at_DomResource_ptr(
    const QList<DomResource *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomResource *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomResource_ptr(QList<DomResource *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomResource::m_attr_location
extern "C" Q_DECL_EXPORT
QString *ritual_get_11DomResource15m_attr_location(DomResource *self) {
  return new QString(self->m_attr_location);
}

//  writes the data member QString DomResource::m_attr_location
extern "C" Q_DECL_EXPORT
void ritual_set_11DomResource15m_attr_location(
    DomResource *self,
    const QString *value) {
  self->m_attr_location = *value;
}

//  reads the data member bool DomResource::m_has_attr_location
extern "C" Q_DECL_EXPORT
bool ritual_get_11DomResource19m_has_attr_location(DomResource *self) {
  return self->m_has_attr_location;
}

//  writes the data member bool DomResource::m_has_attr_location
extern "C" Q_DECL_EXPORT
void ritual_set_11DomResource19m_has_attr_location(
    DomResource *self,
    bool value) {
  self->m_has_attr_location = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomResource, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomResource() {
  return new QMetaType(QMetaType::fromType<DomResource>());
}

//  the QMetaType of QList<DomResource *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomResource_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomResource *>>());
}

//  the QMetaSequence of QList<DomResource *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomResource_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomResource *>>());
}
