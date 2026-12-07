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

//  DomConnections::DomConnections()
extern "C" Q_DECL_EXPORT
DomConnections *ritual_ZN14DomConnectionsC1Ev() {
  return new DomConnections();
}

//  DomConnections::~DomConnections()
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomConnectionsD1Ev(DomConnections *self) {
  delete self;
}

//  void DomConnections::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomConnections4readER16QXmlStreamReader(
    DomConnections *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomConnections::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14DomConnections5writeER16QXmlStreamWriterRK7QString(
    const DomConnections *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomConnection *> DomConnections::elementConnection() const
extern "C" Q_DECL_EXPORT
QList<DomConnection *> *ritual_ZNK14DomConnections17elementConnectionEv(
    const DomConnections *self) {
  return new QList<DomConnection *>(self->elementConnection());
}

//  void DomConnections::setElementConnection(const QList<DomConnection *>
//      &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN14DomConnections20setElementConnectionERK5QListIP13DomConnectionE(
    DomConnections *self,
    const QList<DomConnection *> *a) {
  self->setElementConnection(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomConnections::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_14DomConnections10m_children(DomConnections *self) {
  return self->m_children;
}

//  writes the data member uint DomConnections::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_14DomConnections10m_children(
    DomConnections *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomConnection *> DomConnections::m_connection
extern "C" Q_DECL_EXPORT
QList<DomConnection *> *ritual_get_14DomConnections12m_connection(
    DomConnections *self) {
  return &self->m_connection;
}

//  writes the data member QList<DomConnection *>
//      DomConnections::m_connection
extern "C" Q_DECL_EXPORT
void ritual_set_14DomConnections12m_connection(
    DomConnections *self,
    const QList<DomConnection *> *value) {
  self->m_connection = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomConnections, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomConnections() {
  return new QMetaType(QMetaType::fromType<DomConnections>());
}
