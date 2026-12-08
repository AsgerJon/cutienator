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

//  DomDesignerData::DomDesignerData()
extern "C" Q_DECL_EXPORT
DomDesignerData *ritual_ZN15DomDesignerDataC1Ev() {
  return new DomDesignerData();
}

//  DomDesignerData::~DomDesignerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomDesignerDataD1Ev(DomDesignerData *self) {
  delete self;
}

//  void DomDesignerData::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomDesignerData4readER16QXmlStreamReader(
    DomDesignerData *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomDesignerData::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15DomDesignerData5writeER16QXmlStreamWriterRK7QString(
    const DomDesignerData *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomProperty *> DomDesignerData::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK15DomDesignerData15elementPropertyEv(
    const DomDesignerData *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomDesignerData::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomDesignerData18setElementPropertyERK5QListIP11DomPropertyE(
    DomDesignerData *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomDesignerData::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_15DomDesignerData10m_children(DomDesignerData *self) {
  return self->m_children;
}

//  writes the data member uint DomDesignerData::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_15DomDesignerData10m_children(
    DomDesignerData *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomProperty *> DomDesignerData::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_15DomDesignerData10m_property(
    DomDesignerData *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomDesignerData::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_15DomDesignerData10m_property(
    DomDesignerData *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomDesignerData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomDesignerData() {
  return new QMetaType(QMetaType::fromType<DomDesignerData>());
}
