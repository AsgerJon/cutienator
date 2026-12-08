//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSignalSpyCallbackSet::~QSignalSpyCallbackSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSignalSpyCallbackSetD1Ev(QSignalSpyCallbackSet *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSignalSpyCallbackSet::QSignalSpyCallbackSet()
extern "C" Q_DECL_EXPORT
QSignalSpyCallbackSet *ritual_ZN21QSignalSpyCallbackSetC1Ev() {
  return new QSignalSpyCallbackSet();
}

//  QSignalSpyCallbackSet::QSignalSpyCallbackSet(const QSignalSpyCallbackSet
//      &other)
extern "C" Q_DECL_EXPORT
QSignalSpyCallbackSet *ritual_ZN21QSignalSpyCallbackSetC1ERKS_(
    const QSignalSpyCallbackSet *other) {
  return new QSignalSpyCallbackSet(*other);
}

//  reads the data member BeginCallback
//      QSignalSpyCallbackSet::signal_begin_callback
extern "C" Q_DECL_EXPORT
void *ritual_get_21QSignalSpyCallbackSet21signal_begin_callback(
    QSignalSpyCallbackSet *self) {
  return reinterpret_cast<void *>(self->signal_begin_callback);
}

//  writes the data member BeginCallback
//      QSignalSpyCallbackSet::signal_begin_callback
extern "C" Q_DECL_EXPORT
void ritual_set_21QSignalSpyCallbackSet21signal_begin_callback(
    QSignalSpyCallbackSet *self,
    void *value) {
  self->signal_begin_callback = reinterpret_cast<QSignalSpyCallbackSet::BeginCallback>(value);
}

//  reads the data member BeginCallback
//      QSignalSpyCallbackSet::slot_begin_callback
extern "C" Q_DECL_EXPORT
void *ritual_get_21QSignalSpyCallbackSet19slot_begin_callback(
    QSignalSpyCallbackSet *self) {
  return reinterpret_cast<void *>(self->slot_begin_callback);
}

//  writes the data member BeginCallback
//      QSignalSpyCallbackSet::slot_begin_callback
extern "C" Q_DECL_EXPORT
void ritual_set_21QSignalSpyCallbackSet19slot_begin_callback(
    QSignalSpyCallbackSet *self,
    void *value) {
  self->slot_begin_callback = reinterpret_cast<QSignalSpyCallbackSet::BeginCallback>(value);
}

//  reads the data member EndCallback
//      QSignalSpyCallbackSet::signal_end_callback
extern "C" Q_DECL_EXPORT
void *ritual_get_21QSignalSpyCallbackSet19signal_end_callback(
    QSignalSpyCallbackSet *self) {
  return reinterpret_cast<void *>(self->signal_end_callback);
}

//  writes the data member EndCallback
//      QSignalSpyCallbackSet::signal_end_callback
extern "C" Q_DECL_EXPORT
void ritual_set_21QSignalSpyCallbackSet19signal_end_callback(
    QSignalSpyCallbackSet *self,
    void *value) {
  self->signal_end_callback = reinterpret_cast<QSignalSpyCallbackSet::EndCallback>(value);
}

//  reads the data member EndCallback
//      QSignalSpyCallbackSet::slot_end_callback
extern "C" Q_DECL_EXPORT
void *ritual_get_21QSignalSpyCallbackSet17slot_end_callback(
    QSignalSpyCallbackSet *self) {
  return reinterpret_cast<void *>(self->slot_end_callback);
}

//  writes the data member EndCallback
//      QSignalSpyCallbackSet::slot_end_callback
extern "C" Q_DECL_EXPORT
void ritual_set_21QSignalSpyCallbackSet17slot_end_callback(
    QSignalSpyCallbackSet *self,
    void *value) {
  self->slot_end_callback = reinterpret_cast<QSignalSpyCallbackSet::EndCallback>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSignalSpyCallbackSet, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSignalSpyCallbackSet() {
  return new QMetaType(QMetaType::fromType<QSignalSpyCallbackSet>());
}
