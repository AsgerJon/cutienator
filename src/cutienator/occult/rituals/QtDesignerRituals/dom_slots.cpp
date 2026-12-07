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

//  DomSlots::DomSlots()
extern "C" Q_DECL_EXPORT
DomSlots *ritual_ZN8DomSlotsC1Ev() {
  return new DomSlots();
}

//  DomSlots::~DomSlots()
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomSlotsD1Ev(DomSlots *self) {
  delete self;
}

//  void DomSlots::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomSlots4readER16QXmlStreamReader(
    DomSlots *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSlots::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8DomSlots5writeER16QXmlStreamWriterRK7QString(
    const DomSlots *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QStringList DomSlots::elementSignal() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8DomSlots13elementSignalEv(const DomSlots *self) {
  return new QList<QString>(self->elementSignal());
}

//  void DomSlots::setElementSignal(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomSlots16setElementSignalERK5QListI7QStringE(
    DomSlots *self,
    const QList<QString> *a) {
  self->setElementSignal(*a);
}

//  QStringList DomSlots::elementSlot() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8DomSlots11elementSlotEv(const DomSlots *self) {
  return new QList<QString>(self->elementSlot());
}

//  void DomSlots::setElementSlot(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN8DomSlots14setElementSlotERK5QListI7QStringE(
    DomSlots *self,
    const QList<QString> *a) {
  self->setElementSlot(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomSlots::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_8DomSlots10m_children(DomSlots *self) {
  return self->m_children;
}

//  writes the data member uint DomSlots::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_8DomSlots10m_children(DomSlots *self, uint value) {
  self->m_children = value;
}

//  reads the data member QStringList DomSlots::m_signal
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8DomSlots8m_signal(DomSlots *self) {
  return &self->m_signal;
}

//  writes the data member QStringList DomSlots::m_signal
extern "C" Q_DECL_EXPORT
void ritual_set_8DomSlots8m_signal(
    DomSlots *self,
    const QList<QString> *value) {
  self->m_signal = *value;
}

//  reads the data member QStringList DomSlots::m_slot
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8DomSlots6m_slot(DomSlots *self) {
  return &self->m_slot;
}

//  writes the data member QStringList DomSlots::m_slot
extern "C" Q_DECL_EXPORT
void ritual_set_8DomSlots6m_slot(
    DomSlots *self,
    const QList<QString> *value) {
  self->m_slot = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomSlots, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomSlots() {
  return new QMetaType(QMetaType::fromType<DomSlots>());
}
