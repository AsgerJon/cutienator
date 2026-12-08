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

//  DomActionRef::DomActionRef()
extern "C" Q_DECL_EXPORT
DomActionRef *ritual_ZN12DomActionRefC1Ev() {
  return new DomActionRef();
}

//  DomActionRef::~DomActionRef()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomActionRefD1Ev(DomActionRef *self) {
  delete self;
}

//  void DomActionRef::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomActionRef4readER16QXmlStreamReader(
    DomActionRef *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomActionRef::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12DomActionRef5writeER16QXmlStreamWriterRK7QString(
    const DomActionRef *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomActionRef::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12DomActionRef16hasAttributeNameEv(const DomActionRef *self) {
  return self->hasAttributeName();
}

//  QString DomActionRef::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12DomActionRef13attributeNameEv(
    const DomActionRef *self) {
  return new QString(self->attributeName());
}

//  void DomActionRef::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomActionRef16setAttributeNameERK7QString(
    DomActionRef *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomActionRef::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomActionRef18clearAttributeNameEv(DomActionRef *self) {
  self->clearAttributeName();
}

//  QList<DomActionRef *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomActionRef *> *ritual_list_make_DomActionRef_ptr() {
  return new QList<DomActionRef *>();
}

//  void QList<DomActionRef *>::append(const DomActionRef * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomActionRef_ptr(
    QList<DomActionRef *> *self,
    DomActionRef *element) {
  self->append(element);
}

//  qsizetype QList<DomActionRef *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomActionRef_ptr(
    const QList<DomActionRef *> *self) {
  return self->size();
}

//  const DomActionRef * &QList<DomActionRef *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomActionRef *ritual_list_at_DomActionRef_ptr(
    const QList<DomActionRef *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomActionRef *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomActionRef_ptr(QList<DomActionRef *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomActionRef::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_12DomActionRef11m_attr_name(DomActionRef *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomActionRef::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_12DomActionRef11m_attr_name(
    DomActionRef *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomActionRef::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_12DomActionRef15m_has_attr_name(DomActionRef *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomActionRef::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_12DomActionRef15m_has_attr_name(
    DomActionRef *self,
    bool value) {
  self->m_has_attr_name = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomActionRef, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomActionRef() {
  return new QMetaType(QMetaType::fromType<DomActionRef>());
}

//  the QMetaType of QList<DomActionRef *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomActionRef_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomActionRef *>>());
}

//  the QMetaSequence of QList<DomActionRef *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomActionRef_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomActionRef *>>());
}
