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

//  DomActionGroup::DomActionGroup()
extern "C" Q_DECL_EXPORT
DomActionGroup *ritual_ZN14DomActionGroupC1Ev() {
  return new DomActionGroup();
}

//  DomActionGroup::~DomActionGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroupD1Ev(DomActionGroup *self) {
  delete self;
}

//  void DomActionGroup::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroup4readER16QXmlStreamReader(
    DomActionGroup *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomActionGroup::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14DomActionGroup5writeER16QXmlStreamWriterRK7QString(
    const DomActionGroup *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomActionGroup::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14DomActionGroup16hasAttributeNameEv(
    const DomActionGroup *self) {
  return self->hasAttributeName();
}

//  QString DomActionGroup::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14DomActionGroup13attributeNameEv(
    const DomActionGroup *self) {
  return new QString(self->attributeName());
}

//  void DomActionGroup::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroup16setAttributeNameERK7QString(
    DomActionGroup *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomActionGroup::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroup18clearAttributeNameEv(DomActionGroup *self) {
  self->clearAttributeName();
}

//  QList<DomAction *> DomActionGroup::elementAction() const
extern "C" Q_DECL_EXPORT
QList<DomAction *> *ritual_ZNK14DomActionGroup13elementActionEv(
    const DomActionGroup *self) {
  return new QList<DomAction *>(self->elementAction());
}

//  void DomActionGroup::setElementAction(const QList<DomAction *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroup16setElementActionERK5QListIP9DomActionE(
    DomActionGroup *self,
    const QList<DomAction *> *a) {
  self->setElementAction(*a);
}

//  QList<DomActionGroup *> DomActionGroup::elementActionGroup() const
extern "C" Q_DECL_EXPORT
QList<DomActionGroup *> *ritual_ZNK14DomActionGroup18elementActionGroupEv(
    const DomActionGroup *self) {
  return new QList<DomActionGroup *>(self->elementActionGroup());
}

//  void DomActionGroup::setElementActionGroup(const QList<DomActionGroup *>
//      &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroup21setElementActionGroupERK5QListIPS_E(
    DomActionGroup *self,
    const QList<DomActionGroup *> *a) {
  self->setElementActionGroup(*a);
}

//  QList<DomProperty *> DomActionGroup::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK14DomActionGroup15elementPropertyEv(
    const DomActionGroup *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomActionGroup::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroup18setElementPropertyERK5QListIP11DomPropertyE(
    DomActionGroup *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  QList<DomProperty *> DomActionGroup::elementAttribute() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK14DomActionGroup16elementAttributeEv(
    const DomActionGroup *self) {
  return new QList<DomProperty *>(self->elementAttribute());
}

//  void DomActionGroup::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomActionGroup19setElementAttributeERK5QListIP11DomPropertyE(
    DomActionGroup *self,
    const QList<DomProperty *> *a) {
  self->setElementAttribute(*a);
}

//  QList<DomActionGroup *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomActionGroup *> *ritual_list_make_DomActionGroup_ptr() {
  return new QList<DomActionGroup *>();
}

//  void QList<DomActionGroup *>::append(const DomActionGroup * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomActionGroup_ptr(
    QList<DomActionGroup *> *self,
    DomActionGroup *element) {
  self->append(element);
}

//  qsizetype QList<DomActionGroup *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomActionGroup_ptr(
    const QList<DomActionGroup *> *self) {
  return self->size();
}

//  const DomActionGroup * &QList<DomActionGroup *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomActionGroup *ritual_list_at_DomActionGroup_ptr(
    const QList<DomActionGroup *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomActionGroup *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomActionGroup_ptr(QList<DomActionGroup *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomActionGroup::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_14DomActionGroup11m_attr_name(DomActionGroup *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomActionGroup::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_14DomActionGroup11m_attr_name(
    DomActionGroup *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomActionGroup::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_14DomActionGroup15m_has_attr_name(DomActionGroup *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomActionGroup::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_14DomActionGroup15m_has_attr_name(
    DomActionGroup *self,
    bool value) {
  self->m_has_attr_name = value;
}

//  reads the data member uint DomActionGroup::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_14DomActionGroup10m_children(DomActionGroup *self) {
  return self->m_children;
}

//  writes the data member uint DomActionGroup::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_14DomActionGroup10m_children(
    DomActionGroup *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomAction *> DomActionGroup::m_action
extern "C" Q_DECL_EXPORT
QList<DomAction *> *ritual_get_14DomActionGroup8m_action(
    DomActionGroup *self) {
  return &self->m_action;
}

//  writes the data member QList<DomAction *> DomActionGroup::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_14DomActionGroup8m_action(
    DomActionGroup *self,
    const QList<DomAction *> *value) {
  self->m_action = *value;
}

//  reads the data member QList<DomActionGroup *>
//      DomActionGroup::m_actionGroup
extern "C" Q_DECL_EXPORT
QList<DomActionGroup *> *ritual_get_14DomActionGroup13m_actionGroup(
    DomActionGroup *self) {
  return &self->m_actionGroup;
}

//  writes the data member QList<DomActionGroup *>
//      DomActionGroup::m_actionGroup
extern "C" Q_DECL_EXPORT
void ritual_set_14DomActionGroup13m_actionGroup(
    DomActionGroup *self,
    const QList<DomActionGroup *> *value) {
  self->m_actionGroup = *value;
}

//  reads the data member QList<DomProperty *> DomActionGroup::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_14DomActionGroup10m_property(
    DomActionGroup *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomActionGroup::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_14DomActionGroup10m_property(
    DomActionGroup *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  reads the data member QList<DomProperty *> DomActionGroup::m_attribute
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_14DomActionGroup11m_attribute(
    DomActionGroup *self) {
  return &self->m_attribute;
}

//  writes the data member QList<DomProperty *> DomActionGroup::m_attribute
extern "C" Q_DECL_EXPORT
void ritual_set_14DomActionGroup11m_attribute(
    DomActionGroup *self,
    const QList<DomProperty *> *value) {
  self->m_attribute = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomActionGroup, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomActionGroup() {
  return new QMetaType(QMetaType::fromType<DomActionGroup>());
}

//  the QMetaType of QList<DomActionGroup *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomActionGroup_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomActionGroup *>>());
}

//  the QMetaSequence of QList<DomActionGroup *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomActionGroup_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomActionGroup *>>());
}
