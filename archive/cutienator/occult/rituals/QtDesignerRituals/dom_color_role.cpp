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

//  DomColorRole::DomColorRole()
extern "C" Q_DECL_EXPORT
DomColorRole *ritual_ZN12DomColorRoleC1Ev() {
  return new DomColorRole();
}

//  DomColorRole::~DomColorRole()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomColorRoleD1Ev(DomColorRole *self) {
  delete self;
}

//  void DomColorRole::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomColorRole4readER16QXmlStreamReader(
    DomColorRole *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomColorRole::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK12DomColorRole5writeER16QXmlStreamWriterRK7QString(
    const DomColorRole *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomColorRole::hasAttributeRole() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12DomColorRole16hasAttributeRoleEv(const DomColorRole *self) {
  return self->hasAttributeRole();
}

//  QString DomColorRole::attributeRole() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12DomColorRole13attributeRoleEv(
    const DomColorRole *self) {
  return new QString(self->attributeRole());
}

//  void DomColorRole::setAttributeRole(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomColorRole16setAttributeRoleERK7QString(
    DomColorRole *self,
    const QString *a) {
  self->setAttributeRole(*a);
}

//  void DomColorRole::clearAttributeRole()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomColorRole18clearAttributeRoleEv(DomColorRole *self) {
  self->clearAttributeRole();
}

//  DomBrush *DomColorRole::elementBrush() const
extern "C" Q_DECL_EXPORT
DomBrush *ritual_ZNK12DomColorRole12elementBrushEv(
    const DomColorRole *self) {
  return self->elementBrush();
}

//  DomBrush *DomColorRole::takeElementBrush()
extern "C" Q_DECL_EXPORT
DomBrush *ritual_ZN12DomColorRole16takeElementBrushEv(DomColorRole *self) {
  return self->takeElementBrush();
}

//  void DomColorRole::setElementBrush(DomBrush *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomColorRole15setElementBrushEP8DomBrush(
    DomColorRole *self,
    DomBrush *a) {
  self->setElementBrush(a);
}

//  bool DomColorRole::hasElementBrush() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12DomColorRole15hasElementBrushEv(const DomColorRole *self) {
  return self->hasElementBrush();
}

//  void DomColorRole::clearElementBrush()
extern "C" Q_DECL_EXPORT
void ritual_ZN12DomColorRole17clearElementBrushEv(DomColorRole *self) {
  self->clearElementBrush();
}

//  QList<DomColorRole *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomColorRole *> *ritual_list_make_DomColorRole_ptr() {
  return new QList<DomColorRole *>();
}

//  void QList<DomColorRole *>::append(const DomColorRole * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomColorRole_ptr(
    QList<DomColorRole *> *self,
    DomColorRole *element) {
  self->append(element);
}

//  qsizetype QList<DomColorRole *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomColorRole_ptr(
    const QList<DomColorRole *> *self) {
  return self->size();
}

//  const DomColorRole * &QList<DomColorRole *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomColorRole *ritual_list_at_DomColorRole_ptr(
    const QList<DomColorRole *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomColorRole *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomColorRole_ptr(QList<DomColorRole *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomColorRole::m_attr_role
extern "C" Q_DECL_EXPORT
QString *ritual_get_12DomColorRole11m_attr_role(DomColorRole *self) {
  return new QString(self->m_attr_role);
}

//  writes the data member QString DomColorRole::m_attr_role
extern "C" Q_DECL_EXPORT
void ritual_set_12DomColorRole11m_attr_role(
    DomColorRole *self,
    const QString *value) {
  self->m_attr_role = *value;
}

//  reads the data member bool DomColorRole::m_has_attr_role
extern "C" Q_DECL_EXPORT
bool ritual_get_12DomColorRole15m_has_attr_role(DomColorRole *self) {
  return self->m_has_attr_role;
}

//  writes the data member bool DomColorRole::m_has_attr_role
extern "C" Q_DECL_EXPORT
void ritual_set_12DomColorRole15m_has_attr_role(
    DomColorRole *self,
    bool value) {
  self->m_has_attr_role = value;
}

//  reads the data member uint DomColorRole::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_12DomColorRole10m_children(DomColorRole *self) {
  return self->m_children;
}

//  writes the data member uint DomColorRole::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_12DomColorRole10m_children(DomColorRole *self, uint value) {
  self->m_children = value;
}

//  reads the data member DomBrush * DomColorRole::m_brush
extern "C" Q_DECL_EXPORT
DomBrush *ritual_get_12DomColorRole7m_brush(DomColorRole *self) {
  return self->m_brush;
}

//  writes the data member DomBrush * DomColorRole::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_12DomColorRole7m_brush(DomColorRole *self, DomBrush *value) {
  self->m_brush = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomColorRole, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomColorRole() {
  return new QMetaType(QMetaType::fromType<DomColorRole>());
}

//  the QMetaType of QList<DomColorRole *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomColorRole_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomColorRole *>>());
}

//  the QMetaSequence of QList<DomColorRole *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomColorRole_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomColorRole *>>());
}
