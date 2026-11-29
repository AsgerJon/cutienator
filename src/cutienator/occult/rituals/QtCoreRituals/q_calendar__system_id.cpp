//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcalendar.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcalendar.h>

//  bool QCalendar::SystemId::isInEnum() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QCalendar8SystemId8isInEnumEv(
    const QCalendar::SystemId *self) {
  return self->isInEnum();
}

//  QCalendar::SystemId::SystemId(QCalendar::System e)
extern "C" Q_DECL_EXPORT
QCalendar::SystemId *ritual_ZN9QCalendar8SystemIdC1ENS_6SystemE(
    QCalendar::System e) {
  return new QCalendar::SystemId(e);
}

//  QCalendar::SystemId::SystemId(size_t i)
extern "C" Q_DECL_EXPORT
QCalendar::SystemId *ritual_ZN9QCalendar8SystemIdC1Em(size_t i) {
  return new QCalendar::SystemId(i);
}

//  QCalendar::SystemId::SystemId()
extern "C" Q_DECL_EXPORT
QCalendar::SystemId *ritual_ZN9QCalendar8SystemIdC1Ev() {
  return new QCalendar::SystemId();
}

//  size_t QCalendar::SystemId::index() const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK9QCalendar8SystemId5indexEv(
    const QCalendar::SystemId *self) {
  return self->index();
}

//  bool QCalendar::SystemId::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QCalendar8SystemId7isValidEv(
    const QCalendar::SystemId *self) {
  return self->isValid();
}

//  QCalendar::SystemId::~SystemId()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QCalendar8SystemIdD1Ev(QCalendar::SystemId *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCalendar::SystemId::SystemId(const QCalendar::SystemId &other)
extern "C" Q_DECL_EXPORT
QCalendar::SystemId *ritual_ZN9QCalendar8SystemIdC1ERKS0_(
    const QCalendar::SystemId *other) {
  return new QCalendar::SystemId(*other);
}

//  reads the data member size_t QCalendar::SystemId::id
extern "C" Q_DECL_EXPORT
size_t ritual_get_9QCalendar8SystemId2id(QCalendar::SystemId *self) {
  return self->id;
}

//  writes the data member size_t QCalendar::SystemId::id
extern "C" Q_DECL_EXPORT
void ritual_set_9QCalendar8SystemId2id(
    QCalendar::SystemId *self,
    size_t value) {
  self->id = value;
}
