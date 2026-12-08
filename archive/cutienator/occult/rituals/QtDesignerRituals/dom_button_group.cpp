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

//  DomButtonGroup::DomButtonGroup()
extern "C" Q_DECL_EXPORT
DomButtonGroup *ritual_ZN14DomButtonGroupC1Ev() {
  return new DomButtonGroup();
}

//  DomButtonGroup::~DomButtonGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomButtonGroupD1Ev(DomButtonGroup *self) {
  delete self;
}

//  void DomButtonGroup::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomButtonGroup4readER16QXmlStreamReader(
    DomButtonGroup *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomButtonGroup::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14DomButtonGroup5writeER16QXmlStreamWriterRK7QString(
    const DomButtonGroup *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomButtonGroup::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14DomButtonGroup16hasAttributeNameEv(
    const DomButtonGroup *self) {
  return self->hasAttributeName();
}

//  QString DomButtonGroup::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14DomButtonGroup13attributeNameEv(
    const DomButtonGroup *self) {
  return new QString(self->attributeName());
}

//  void DomButtonGroup::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomButtonGroup16setAttributeNameERK7QString(
    DomButtonGroup *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomButtonGroup::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomButtonGroup18clearAttributeNameEv(DomButtonGroup *self) {
  self->clearAttributeName();
}

//  QList<DomProperty *> DomButtonGroup::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK14DomButtonGroup15elementPropertyEv(
    const DomButtonGroup *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomButtonGroup::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomButtonGroup18setElementPropertyERK5QListIP11DomPropertyE(
    DomButtonGroup *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  QList<DomProperty *> DomButtonGroup::elementAttribute() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK14DomButtonGroup16elementAttributeEv(
    const DomButtonGroup *self) {
  return new QList<DomProperty *>(self->elementAttribute());
}

//  void DomButtonGroup::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomButtonGroup19setElementAttributeERK5QListIP11DomPropertyE(
    DomButtonGroup *self,
    const QList<DomProperty *> *a) {
  self->setElementAttribute(*a);
}

//  QList<DomButtonGroup *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomButtonGroup *> *ritual_list_make_DomButtonGroup_ptr() {
  return new QList<DomButtonGroup *>();
}

//  void QList<DomButtonGroup *>::append(const DomButtonGroup * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomButtonGroup_ptr(
    QList<DomButtonGroup *> *self,
    DomButtonGroup *element) {
  self->append(element);
}

//  qsizetype QList<DomButtonGroup *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomButtonGroup_ptr(
    const QList<DomButtonGroup *> *self) {
  return self->size();
}

//  const DomButtonGroup * &QList<DomButtonGroup *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomButtonGroup *ritual_list_at_DomButtonGroup_ptr(
    const QList<DomButtonGroup *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomButtonGroup *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomButtonGroup_ptr(QList<DomButtonGroup *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomButtonGroup::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_14DomButtonGroup11m_attr_name(DomButtonGroup *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomButtonGroup::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_14DomButtonGroup11m_attr_name(
    DomButtonGroup *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomButtonGroup::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_14DomButtonGroup15m_has_attr_name(DomButtonGroup *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomButtonGroup::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_14DomButtonGroup15m_has_attr_name(
    DomButtonGroup *self,
    bool value) {
  self->m_has_attr_name = value;
}

//  reads the data member uint DomButtonGroup::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_14DomButtonGroup10m_children(DomButtonGroup *self) {
  return self->m_children;
}

//  writes the data member uint DomButtonGroup::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_14DomButtonGroup10m_children(
    DomButtonGroup *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomProperty *> DomButtonGroup::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_14DomButtonGroup10m_property(
    DomButtonGroup *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomButtonGroup::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_14DomButtonGroup10m_property(
    DomButtonGroup *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  reads the data member QList<DomProperty *> DomButtonGroup::m_attribute
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_14DomButtonGroup11m_attribute(
    DomButtonGroup *self) {
  return &self->m_attribute;
}

//  writes the data member QList<DomProperty *> DomButtonGroup::m_attribute
extern "C" Q_DECL_EXPORT
void ritual_set_14DomButtonGroup11m_attribute(
    DomButtonGroup *self,
    const QList<DomProperty *> *value) {
  self->m_attribute = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomButtonGroup, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomButtonGroup() {
  return new QMetaType(QMetaType::fromType<DomButtonGroup>());
}

//  the QMetaType of QList<DomButtonGroup *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomButtonGroup_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomButtonGroup *>>());
}

//  the QMetaSequence of QList<DomButtonGroup *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomButtonGroup_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomButtonGroup *>>());
}
