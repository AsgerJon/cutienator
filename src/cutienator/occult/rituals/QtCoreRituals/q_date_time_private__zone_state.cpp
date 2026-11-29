//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qdatetime_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qdatetime_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QDateTimePrivate::ZoneState::ZoneState(qint64 local)
extern "C" Q_DECL_EXPORT
QDateTimePrivate::ZoneState *ritual_ZN16QDateTimePrivate9ZoneStateC1Ex(
    qint64 local) {
  return new QDateTimePrivate::ZoneState(local);
}

//  QDateTimePrivate::ZoneState::ZoneState(qint64 w, int o, DaylightStatus d,
//      bool v)
extern "C" Q_DECL_EXPORT
QDateTimePrivate::ZoneState *ritual_ZN16QDateTimePrivate9ZoneStateC1ExiNS_14DaylightStatusEb(
    qint64 w,
    int o,
    QDateTimePrivate::DaylightStatus d,
    bool v) {
  return new QDateTimePrivate::ZoneState(w, o, d, v);
}

//  QDateTimePrivate::ZoneState::~ZoneState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QDateTimePrivate9ZoneStateD1Ev(
    QDateTimePrivate::ZoneState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDateTimePrivate::ZoneState::ZoneState(const QDateTimePrivate::ZoneState
//      &other)
extern "C" Q_DECL_EXPORT
QDateTimePrivate::ZoneState *ritual_ZN16QDateTimePrivate9ZoneStateC1ERKS0_(
    const QDateTimePrivate::ZoneState *other) {
  return new QDateTimePrivate::ZoneState(*other);
}

//  reads the data member qint64 QDateTimePrivate::ZoneState::when
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QDateTimePrivate9ZoneState4when(
    QDateTimePrivate::ZoneState *self) {
  return self->when;
}

//  writes the data member qint64 QDateTimePrivate::ZoneState::when
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate9ZoneState4when(
    QDateTimePrivate::ZoneState *self,
    qint64 value) {
  self->when = value;
}

//  reads the data member int QDateTimePrivate::ZoneState::offset
extern "C" Q_DECL_EXPORT
int ritual_get_16QDateTimePrivate9ZoneState6offset(
    QDateTimePrivate::ZoneState *self) {
  return self->offset;
}

//  writes the data member int QDateTimePrivate::ZoneState::offset
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate9ZoneState6offset(
    QDateTimePrivate::ZoneState *self,
    int value) {
  self->offset = value;
}

//  reads the data member DaylightStatus QDateTimePrivate::ZoneState::dst
extern "C" Q_DECL_EXPORT
QDateTimePrivate::DaylightStatus ritual_get_16QDateTimePrivate9ZoneState3dst(
    QDateTimePrivate::ZoneState *self) {
  return self->dst;
}

//  writes the data member DaylightStatus QDateTimePrivate::ZoneState::dst
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate9ZoneState3dst(
    QDateTimePrivate::ZoneState *self,
    QDateTimePrivate::DaylightStatus value) {
  self->dst = value;
}

//  reads the data member bool QDateTimePrivate::ZoneState::valid
extern "C" Q_DECL_EXPORT
bool ritual_get_16QDateTimePrivate9ZoneState5valid(
    QDateTimePrivate::ZoneState *self) {
  return self->valid;
}

//  writes the data member bool QDateTimePrivate::ZoneState::valid
extern "C" Q_DECL_EXPORT
void ritual_set_16QDateTimePrivate9ZoneState5valid(
    QDateTimePrivate::ZoneState *self,
    bool value) {
  self->valid = value;
}
