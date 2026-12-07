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

//  DomStringPropertySpecification::DomStringPropertySpecification()
extern "C" Q_DECL_EXPORT
DomStringPropertySpecification *ritual_ZN30DomStringPropertySpecificationC1Ev() {
  return new DomStringPropertySpecification();
}

//  DomStringPropertySpecification::~DomStringPropertySpecification()
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecificationD1Ev(
    DomStringPropertySpecification *self) {
  delete self;
}

//  void DomStringPropertySpecification::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecification4readER16QXmlStreamReader(
    DomStringPropertySpecification *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomStringPropertySpecification::write(QXmlStreamWriter &writer,
//      const QString &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK30DomStringPropertySpecification5writeER16QXmlStreamWriterRK7QString(
    const DomStringPropertySpecification *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomStringPropertySpecification::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30DomStringPropertySpecification16hasAttributeNameEv(
    const DomStringPropertySpecification *self) {
  return self->hasAttributeName();
}

//  QString DomStringPropertySpecification::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30DomStringPropertySpecification13attributeNameEv(
    const DomStringPropertySpecification *self) {
  return new QString(self->attributeName());
}

//  void DomStringPropertySpecification::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecification16setAttributeNameERK7QString(
    DomStringPropertySpecification *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomStringPropertySpecification::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecification18clearAttributeNameEv(
    DomStringPropertySpecification *self) {
  self->clearAttributeName();
}

//  bool DomStringPropertySpecification::hasAttributeType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30DomStringPropertySpecification16hasAttributeTypeEv(
    const DomStringPropertySpecification *self) {
  return self->hasAttributeType();
}

//  QString DomStringPropertySpecification::attributeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30DomStringPropertySpecification13attributeTypeEv(
    const DomStringPropertySpecification *self) {
  return new QString(self->attributeType());
}

//  void DomStringPropertySpecification::setAttributeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecification16setAttributeTypeERK7QString(
    DomStringPropertySpecification *self,
    const QString *a) {
  self->setAttributeType(*a);
}

//  void DomStringPropertySpecification::clearAttributeType()
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecification18clearAttributeTypeEv(
    DomStringPropertySpecification *self) {
  self->clearAttributeType();
}

//  bool DomStringPropertySpecification::hasAttributeNotr() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30DomStringPropertySpecification16hasAttributeNotrEv(
    const DomStringPropertySpecification *self) {
  return self->hasAttributeNotr();
}

//  QString DomStringPropertySpecification::attributeNotr() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30DomStringPropertySpecification13attributeNotrEv(
    const DomStringPropertySpecification *self) {
  return new QString(self->attributeNotr());
}

//  void DomStringPropertySpecification::setAttributeNotr(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecification16setAttributeNotrERK7QString(
    DomStringPropertySpecification *self,
    const QString *a) {
  self->setAttributeNotr(*a);
}

//  void DomStringPropertySpecification::clearAttributeNotr()
extern "C" Q_DECL_EXPORT
void ritual_ZN30DomStringPropertySpecification18clearAttributeNotrEv(
    DomStringPropertySpecification *self) {
  self->clearAttributeNotr();
}

//  QList<DomStringPropertySpecification *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomStringPropertySpecification *> *ritual_list_make_DomStringPropertySpecification_ptr() {
  return new QList<DomStringPropertySpecification *>();
}

//  void QList<DomStringPropertySpecification *>::append(const
//      DomStringPropertySpecification * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomStringPropertySpecification_ptr(
    QList<DomStringPropertySpecification *> *self,
    DomStringPropertySpecification *element) {
  self->append(element);
}

//  qsizetype QList<DomStringPropertySpecification *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomStringPropertySpecification_ptr(
    const QList<DomStringPropertySpecification *> *self) {
  return self->size();
}

//  const DomStringPropertySpecification *
//      &QList<DomStringPropertySpecification *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomStringPropertySpecification *ritual_list_at_DomStringPropertySpecification_ptr(
    const QList<DomStringPropertySpecification *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomStringPropertySpecification *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomStringPropertySpecification_ptr(
    QList<DomStringPropertySpecification *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomStringPropertySpecification::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_30DomStringPropertySpecification11m_attr_name(
    DomStringPropertySpecification *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString
//      DomStringPropertySpecification::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_30DomStringPropertySpecification11m_attr_name(
    DomStringPropertySpecification *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool
//      DomStringPropertySpecification::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_30DomStringPropertySpecification15m_has_attr_name(
    DomStringPropertySpecification *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool
//      DomStringPropertySpecification::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_30DomStringPropertySpecification15m_has_attr_name(
    DomStringPropertySpecification *self,
    bool value) {
  self->m_has_attr_name = value;
}

//  reads the data member QString DomStringPropertySpecification::m_attr_type
extern "C" Q_DECL_EXPORT
QString *ritual_get_30DomStringPropertySpecification11m_attr_type(
    DomStringPropertySpecification *self) {
  return new QString(self->m_attr_type);
}

//  writes the data member QString
//      DomStringPropertySpecification::m_attr_type
extern "C" Q_DECL_EXPORT
void ritual_set_30DomStringPropertySpecification11m_attr_type(
    DomStringPropertySpecification *self,
    const QString *value) {
  self->m_attr_type = *value;
}

//  reads the data member bool
//      DomStringPropertySpecification::m_has_attr_type
extern "C" Q_DECL_EXPORT
bool ritual_get_30DomStringPropertySpecification15m_has_attr_type(
    DomStringPropertySpecification *self) {
  return self->m_has_attr_type;
}

//  writes the data member bool
//      DomStringPropertySpecification::m_has_attr_type
extern "C" Q_DECL_EXPORT
void ritual_set_30DomStringPropertySpecification15m_has_attr_type(
    DomStringPropertySpecification *self,
    bool value) {
  self->m_has_attr_type = value;
}

//  reads the data member QString DomStringPropertySpecification::m_attr_notr
extern "C" Q_DECL_EXPORT
QString *ritual_get_30DomStringPropertySpecification11m_attr_notr(
    DomStringPropertySpecification *self) {
  return new QString(self->m_attr_notr);
}

//  writes the data member QString
//      DomStringPropertySpecification::m_attr_notr
extern "C" Q_DECL_EXPORT
void ritual_set_30DomStringPropertySpecification11m_attr_notr(
    DomStringPropertySpecification *self,
    const QString *value) {
  self->m_attr_notr = *value;
}

//  reads the data member bool
//      DomStringPropertySpecification::m_has_attr_notr
extern "C" Q_DECL_EXPORT
bool ritual_get_30DomStringPropertySpecification15m_has_attr_notr(
    DomStringPropertySpecification *self) {
  return self->m_has_attr_notr;
}

//  writes the data member bool
//      DomStringPropertySpecification::m_has_attr_notr
extern "C" Q_DECL_EXPORT
void ritual_set_30DomStringPropertySpecification15m_has_attr_notr(
    DomStringPropertySpecification *self,
    bool value) {
  self->m_has_attr_notr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomStringPropertySpecification, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomStringPropertySpecification() {
  return new QMetaType(QMetaType::fromType<DomStringPropertySpecification>());
}

//  the QMetaType of QList<DomStringPropertySpecification *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomStringPropertySpecification_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomStringPropertySpecification *>>());
}

//  the QMetaSequence of QList<DomStringPropertySpecification *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomStringPropertySpecification_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomStringPropertySpecification *>>());
}
