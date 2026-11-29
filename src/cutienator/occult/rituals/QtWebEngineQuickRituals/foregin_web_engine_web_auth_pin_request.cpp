//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeginWebEngineWebAuthPinRequest::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN33ForeginWebEngineWebAuthPinRequest20qt_qmlMarker_foreignEv(
    ForeginWebEngineWebAuthPinRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeginWebEngineWebAuthPinRequest::~ForeginWebEngineWebAuthPinRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN33ForeginWebEngineWebAuthPinRequestD1Ev(
    ForeginWebEngineWebAuthPinRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeginWebEngineWebAuthPinRequest::ForeginWebEngineWebAuthPinRequest()
extern "C" Q_DECL_EXPORT
ForeginWebEngineWebAuthPinRequest *ritual_ZN33ForeginWebEngineWebAuthPinRequestC1Ev() {
  return new ForeginWebEngineWebAuthPinRequest();
}

//  ForeginWebEngineWebAuthPinRequest::ForeginWebEngineWebAuthPinRequest(cons
//      t ForeginWebEngineWebAuthPinRequest &other)
extern "C" Q_DECL_EXPORT
ForeginWebEngineWebAuthPinRequest *ritual_ZN33ForeginWebEngineWebAuthPinRequestC1ERKS_(
    const ForeginWebEngineWebAuthPinRequest *other) {
  return new ForeginWebEngineWebAuthPinRequest(*other);
}
