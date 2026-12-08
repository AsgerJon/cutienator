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

//  DomPropertySpecifications::DomPropertySpecifications()
extern "C" Q_DECL_EXPORT
DomPropertySpecifications *ritual_ZN25DomPropertySpecificationsC1Ev() {
  return new DomPropertySpecifications();
}

//  DomPropertySpecifications::~DomPropertySpecifications()
extern "C" Q_DECL_EXPORT
void ritual_ZN25DomPropertySpecificationsD1Ev(
    DomPropertySpecifications *self) {
  delete self;
}

//  void DomPropertySpecifications::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN25DomPropertySpecifications4readER16QXmlStreamReader(
    DomPropertySpecifications *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPropertySpecifications::write(QXmlStreamWriter &writer, const
//      QString &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25DomPropertySpecifications5writeER16QXmlStreamWriterRK7QString(
    const DomPropertySpecifications *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomPropertyToolTip *> DomPropertySpecifications::elementTooltip()
//      const
extern "C" Q_DECL_EXPORT
QList<DomPropertyToolTip *> *ritual_ZNK25DomPropertySpecifications14elementTooltipEv(
    const DomPropertySpecifications *self) {
  return new QList<DomPropertyToolTip *>(self->elementTooltip());
}

//  void DomPropertySpecifications::setElementTooltip(const
//      QList<DomPropertyToolTip *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN25DomPropertySpecifications17setElementTooltipERK5QListIP18DomPropertyToolTipE(
    DomPropertySpecifications *self,
    const QList<DomPropertyToolTip *> *a) {
  self->setElementTooltip(*a);
}

//  QList<DomStringPropertySpecification *>
//      DomPropertySpecifications::elementStringpropertyspecification() const
extern "C" Q_DECL_EXPORT
QList<DomStringPropertySpecification *> *ritual_ZNK25DomPropertySpecifications34elementStringpropertyspecificationEv(
    const DomPropertySpecifications *self) {
  return new QList<DomStringPropertySpecification *>(
      self->elementStringpropertyspecification());
}

//  void
//      DomPropertySpecifications::setElementStringpropertyspecification(cons
//      t QList<DomStringPropertySpecification *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN25DomPropertySpecifications37setElementStringpropertyspecificationERK5QListIP30DomStringPropertySpecificationE(
    DomPropertySpecifications *self,
    const QList<DomStringPropertySpecification *> *a) {
  self->setElementStringpropertyspecification(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomPropertySpecifications::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_25DomPropertySpecifications10m_children(
    DomPropertySpecifications *self) {
  return self->m_children;
}

//  writes the data member uint DomPropertySpecifications::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_25DomPropertySpecifications10m_children(
    DomPropertySpecifications *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomPropertyToolTip *>
//      DomPropertySpecifications::m_tooltip
extern "C" Q_DECL_EXPORT
QList<DomPropertyToolTip *> *ritual_get_25DomPropertySpecifications9m_tooltip(
    DomPropertySpecifications *self) {
  return &self->m_tooltip;
}

//  writes the data member QList<DomPropertyToolTip *>
//      DomPropertySpecifications::m_tooltip
extern "C" Q_DECL_EXPORT
void ritual_set_25DomPropertySpecifications9m_tooltip(
    DomPropertySpecifications *self,
    const QList<DomPropertyToolTip *> *value) {
  self->m_tooltip = *value;
}

//  reads the data member QList<DomStringPropertySpecification *>
//      DomPropertySpecifications::m_stringpropertyspecification
extern "C" Q_DECL_EXPORT
QList<DomStringPropertySpecification *> *ritual_get_25DomPropertySpecifications29m_stringpropertyspecification(
    DomPropertySpecifications *self) {
  return &self->m_stringpropertyspecification;
}

//  writes the data member QList<DomStringPropertySpecification *>
//      DomPropertySpecifications::m_stringpropertyspecification
extern "C" Q_DECL_EXPORT
void ritual_set_25DomPropertySpecifications29m_stringpropertyspecification(
    DomPropertySpecifications *self,
    const QList<DomStringPropertySpecification *> *value) {
  self->m_stringpropertyspecification = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomPropertySpecifications, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomPropertySpecifications() {
  return new QMetaType(QMetaType::fromType<DomPropertySpecifications>());
}
