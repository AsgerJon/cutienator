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

//  DomButtonGroups::DomButtonGroups()
extern "C" Q_DECL_EXPORT
DomButtonGroups *ritual_ZN15DomButtonGroupsC1Ev() {
  return new DomButtonGroups();
}

//  DomButtonGroups::~DomButtonGroups()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomButtonGroupsD1Ev(DomButtonGroups *self) {
  delete self;
}

//  void DomButtonGroups::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomButtonGroups4readER16QXmlStreamReader(
    DomButtonGroups *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomButtonGroups::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15DomButtonGroups5writeER16QXmlStreamWriterRK7QString(
    const DomButtonGroups *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomButtonGroup *> DomButtonGroups::elementButtonGroup() const
extern "C" Q_DECL_EXPORT
QList<DomButtonGroup *> *ritual_ZNK15DomButtonGroups18elementButtonGroupEv(
    const DomButtonGroups *self) {
  return new QList<DomButtonGroup *>(self->elementButtonGroup());
}

//  void DomButtonGroups::setElementButtonGroup(const QList<DomButtonGroup *>
//      &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomButtonGroups21setElementButtonGroupERK5QListIP14DomButtonGroupE(
    DomButtonGroups *self,
    const QList<DomButtonGroup *> *a) {
  self->setElementButtonGroup(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomButtonGroups::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_15DomButtonGroups10m_children(DomButtonGroups *self) {
  return self->m_children;
}

//  writes the data member uint DomButtonGroups::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_15DomButtonGroups10m_children(
    DomButtonGroups *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomButtonGroup *>
//      DomButtonGroups::m_buttonGroup
extern "C" Q_DECL_EXPORT
QList<DomButtonGroup *> *ritual_get_15DomButtonGroups13m_buttonGroup(
    DomButtonGroups *self) {
  return &self->m_buttonGroup;
}

//  writes the data member QList<DomButtonGroup *>
//      DomButtonGroups::m_buttonGroup
extern "C" Q_DECL_EXPORT
void ritual_set_15DomButtonGroups13m_buttonGroup(
    DomButtonGroups *self,
    const QList<DomButtonGroup *> *value) {
  self->m_buttonGroup = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomButtonGroups, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomButtonGroups() {
  return new QMetaType(QMetaType::fromType<DomButtonGroups>());
}
