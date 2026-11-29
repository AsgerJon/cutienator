//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiPassResourceTracker::UsageState::~UsageState()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiPassResourceTracker10UsageStateD1Ev(
    QRhiPassResourceTracker::UsageState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiPassResourceTracker::UsageState::UsageState()
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::UsageState *ritual_ZN23QRhiPassResourceTracker10UsageStateC1Ev() {
  return new QRhiPassResourceTracker::UsageState();
}

//  QRhiPassResourceTracker::UsageState::UsageState(const
//      QRhiPassResourceTracker::UsageState &other)
extern "C" Q_DECL_EXPORT
QRhiPassResourceTracker::UsageState *ritual_ZN23QRhiPassResourceTracker10UsageStateC1ERKS0_(
    const QRhiPassResourceTracker::UsageState *other) {
  return new QRhiPassResourceTracker::UsageState(*other);
}

//  reads the data member int QRhiPassResourceTracker::UsageState::layout
extern "C" Q_DECL_EXPORT
int ritual_get_23QRhiPassResourceTracker10UsageState6layout(
    QRhiPassResourceTracker::UsageState *self) {
  return self->layout;
}

//  writes the data member int QRhiPassResourceTracker::UsageState::layout
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker10UsageState6layout(
    QRhiPassResourceTracker::UsageState *self,
    int value) {
  self->layout = value;
}

//  reads the data member int QRhiPassResourceTracker::UsageState::access
extern "C" Q_DECL_EXPORT
int ritual_get_23QRhiPassResourceTracker10UsageState6access(
    QRhiPassResourceTracker::UsageState *self) {
  return self->access;
}

//  writes the data member int QRhiPassResourceTracker::UsageState::access
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker10UsageState6access(
    QRhiPassResourceTracker::UsageState *self,
    int value) {
  self->access = value;
}

//  reads the data member int QRhiPassResourceTracker::UsageState::stage
extern "C" Q_DECL_EXPORT
int ritual_get_23QRhiPassResourceTracker10UsageState5stage(
    QRhiPassResourceTracker::UsageState *self) {
  return self->stage;
}

//  writes the data member int QRhiPassResourceTracker::UsageState::stage
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiPassResourceTracker10UsageState5stage(
    QRhiPassResourceTracker::UsageState *self,
    int value) {
  self->stage = value;
}
