//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/6.12.0/QtNfc/private/qnearfieldtarget_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNfc/6.12.0/QtNfc/private/qtnfcglobal_p.h>
#include <QtNfc/QtNfc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/6.12.0/QtNfc/private/qnearfieldtarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNearFieldTarget::RequestIdPrivate::~RequestIdPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNearFieldTarget16RequestIdPrivateD1Ev(
    QNearFieldTarget::RequestIdPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QNearFieldTarget::RequestIdPrivate::RequestIdPrivate()
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestIdPrivate *ritual_ZN16QNearFieldTarget16RequestIdPrivateC1Ev() {
  return new QNearFieldTarget::RequestIdPrivate();
}

//  QNearFieldTarget::RequestIdPrivate::RequestIdPrivate(const
//      QNearFieldTarget::RequestIdPrivate &other)
extern "C" Q_DECL_EXPORT
QNearFieldTarget::RequestIdPrivate *ritual_ZN16QNearFieldTarget16RequestIdPrivateC1ERKS0_(
    const QNearFieldTarget::RequestIdPrivate *other) {
  return new QNearFieldTarget::RequestIdPrivate(*other);
}
