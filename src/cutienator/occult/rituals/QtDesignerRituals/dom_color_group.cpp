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

//  DomColorGroup::DomColorGroup()
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_ZN13DomColorGroupC1Ev() {
  return new DomColorGroup();
}

//  DomColorGroup::~DomColorGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomColorGroupD1Ev(DomColorGroup *self) {
  delete self;
}

//  void DomColorGroup::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomColorGroup4readER16QXmlStreamReader(
    DomColorGroup *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomColorGroup::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13DomColorGroup5writeER16QXmlStreamWriterRK7QString(
    const DomColorGroup *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomColorRole *> DomColorGroup::elementColorRole() const
extern "C" Q_DECL_EXPORT
QList<DomColorRole *> *ritual_ZNK13DomColorGroup16elementColorRoleEv(
    const DomColorGroup *self) {
  return new QList<DomColorRole *>(self->elementColorRole());
}

//  void DomColorGroup::setElementColorRole(const QList<DomColorRole *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomColorGroup19setElementColorRoleERK5QListIP12DomColorRoleE(
    DomColorGroup *self,
    const QList<DomColorRole *> *a) {
  self->setElementColorRole(*a);
}

//  QList<DomColor *> DomColorGroup::elementColor() const
extern "C" Q_DECL_EXPORT
QList<DomColor *> *ritual_ZNK13DomColorGroup12elementColorEv(
    const DomColorGroup *self) {
  return new QList<DomColor *>(self->elementColor());
}

//  void DomColorGroup::setElementColor(const QList<DomColor *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN13DomColorGroup15setElementColorERK5QListIP8DomColorE(
    DomColorGroup *self,
    const QList<DomColor *> *a) {
  self->setElementColor(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomColorGroup::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_13DomColorGroup10m_children(DomColorGroup *self) {
  return self->m_children;
}

//  writes the data member uint DomColorGroup::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_13DomColorGroup10m_children(
    DomColorGroup *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomColorRole *> DomColorGroup::m_colorRole
extern "C" Q_DECL_EXPORT
QList<DomColorRole *> *ritual_get_13DomColorGroup11m_colorRole(
    DomColorGroup *self) {
  return &self->m_colorRole;
}

//  writes the data member QList<DomColorRole *> DomColorGroup::m_colorRole
extern "C" Q_DECL_EXPORT
void ritual_set_13DomColorGroup11m_colorRole(
    DomColorGroup *self,
    const QList<DomColorRole *> *value) {
  self->m_colorRole = *value;
}

//  reads the data member QList<DomColor *> DomColorGroup::m_color
extern "C" Q_DECL_EXPORT
QList<DomColor *> *ritual_get_13DomColorGroup7m_color(DomColorGroup *self) {
  return &self->m_color;
}

//  writes the data member QList<DomColor *> DomColorGroup::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_13DomColorGroup7m_color(
    DomColorGroup *self,
    const QList<DomColor *> *value) {
  self->m_color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomColorGroup, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomColorGroup() {
  return new QMetaType(QMetaType::fromType<DomColorGroup>());
}
