//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4estable_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4estable_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::ESTable::ShiftObserver::next()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47ESTable13ShiftObserver4nextEv(
    QV4::ESTable::ShiftObserver *self) {
  self->next();
}

//  QV4::ESTable::ShiftObserver::~ShiftObserver()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV47ESTable13ShiftObserverD1Ev(
    QV4::ESTable::ShiftObserver *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::ESTable::ShiftObserver::ShiftObserver()
extern "C" Q_DECL_EXPORT
QV4::ESTable::ShiftObserver *ritual_ZN3QV47ESTable13ShiftObserverC1Ev() {
  return new QV4::ESTable::ShiftObserver();
}

//  QV4::ESTable::ShiftObserver::ShiftObserver(const
//      QV4::ESTable::ShiftObserver &other)
extern "C" Q_DECL_EXPORT
QV4::ESTable::ShiftObserver *ritual_ZN3QV47ESTable13ShiftObserverC1ERKS1_(
    const QV4::ESTable::ShiftObserver *other) {
  return new QV4::ESTable::ShiftObserver(*other);
}

//  reads the data member uint QV4::ESTable::ShiftObserver::pivot
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV47ESTable13ShiftObserver5pivot(
    QV4::ESTable::ShiftObserver *self) {
  return self->pivot;
}

//  writes the data member uint QV4::ESTable::ShiftObserver::pivot
extern "C" Q_DECL_EXPORT
void ritual_set_3QV47ESTable13ShiftObserver5pivot(
    QV4::ESTable::ShiftObserver *self,
    uint value) {
  self->pivot = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::ESTable::ShiftObserver, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ESTable_ShiftObserver() {
  return new QMetaType(QMetaType::fromType<QV4::ESTable::ShiftObserver>());
}
