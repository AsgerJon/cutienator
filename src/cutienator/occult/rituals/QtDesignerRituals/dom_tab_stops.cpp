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

//  DomTabStops::DomTabStops()
extern "C" Q_DECL_EXPORT
DomTabStops *ritual_ZN11DomTabStopsC1Ev() {
  return new DomTabStops();
}

//  DomTabStops::~DomTabStops()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomTabStopsD1Ev(DomTabStops *self) {
  delete self;
}

//  void DomTabStops::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomTabStops4readER16QXmlStreamReader(
    DomTabStops *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomTabStops::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11DomTabStops5writeER16QXmlStreamWriterRK7QString(
    const DomTabStops *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QStringList DomTabStops::elementTabStop() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11DomTabStops14elementTabStopEv(
    const DomTabStops *self) {
  return new QList<QString>(self->elementTabStop());
}

//  void DomTabStops::setElementTabStop(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomTabStops17setElementTabStopERK5QListI7QStringE(
    DomTabStops *self,
    const QList<QString> *a) {
  self->setElementTabStop(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomTabStops::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_11DomTabStops10m_children(DomTabStops *self) {
  return self->m_children;
}

//  writes the data member uint DomTabStops::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_11DomTabStops10m_children(DomTabStops *self, uint value) {
  self->m_children = value;
}

//  reads the data member QStringList DomTabStops::m_tabStop
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11DomTabStops9m_tabStop(DomTabStops *self) {
  return &self->m_tabStop;
}

//  writes the data member QStringList DomTabStops::m_tabStop
extern "C" Q_DECL_EXPORT
void ritual_set_11DomTabStops9m_tabStop(
    DomTabStops *self,
    const QList<QString> *value) {
  self->m_tabStop = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomTabStops, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomTabStops() {
  return new QMetaType(QMetaType::fromType<DomTabStops>());
}
