//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineCertificateError::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN32ForeignWebEngineCertificateError20qt_qmlMarker_foreignEv(
    ForeignWebEngineCertificateError *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineCertificateError::~ForeignWebEngineCertificateError()
extern "C" Q_DECL_EXPORT
void ritual_ZN32ForeignWebEngineCertificateErrorD1Ev(
    ForeignWebEngineCertificateError *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineCertificateError::ForeignWebEngineCertificateError()
extern "C" Q_DECL_EXPORT
ForeignWebEngineCertificateError *ritual_ZN32ForeignWebEngineCertificateErrorC1Ev() {
  return new ForeignWebEngineCertificateError();
}

//  ForeignWebEngineCertificateError::ForeignWebEngineCertificateError(const
//      ForeignWebEngineCertificateError &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineCertificateError *ritual_ZN32ForeignWebEngineCertificateErrorC1ERKS_(
    const ForeignWebEngineCertificateError *other) {
  return new ForeignWebEngineCertificateError(*other);
}
