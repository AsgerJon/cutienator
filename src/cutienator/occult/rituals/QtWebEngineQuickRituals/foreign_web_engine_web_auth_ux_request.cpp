//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineWebAuthUxRequest::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN32ForeignWebEngineWebAuthUxRequest20qt_qmlMarker_foreignEv(
    ForeignWebEngineWebAuthUxRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  void ForeignWebEngineWebAuthUxRequest::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN32ForeignWebEngineWebAuthUxRequest24qt_qmlMarker_uncreatableEv(
    ForeignWebEngineWebAuthUxRequest *self) {
  self->qt_qmlMarker_uncreatable();
}

//  ForeignWebEngineWebAuthUxRequest::~ForeignWebEngineWebAuthUxRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN32ForeignWebEngineWebAuthUxRequestD1Ev(
    ForeignWebEngineWebAuthUxRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineWebAuthUxRequest::ForeignWebEngineWebAuthUxRequest()
extern "C" Q_DECL_EXPORT
ForeignWebEngineWebAuthUxRequest *ritual_ZN32ForeignWebEngineWebAuthUxRequestC1Ev() {
  return new ForeignWebEngineWebAuthUxRequest();
}

//  ForeignWebEngineWebAuthUxRequest::ForeignWebEngineWebAuthUxRequest(const
//      ForeignWebEngineWebAuthUxRequest &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineWebAuthUxRequest *ritual_ZN32ForeignWebEngineWebAuthUxRequestC1ERKS_(
    const ForeignWebEngineWebAuthUxRequest *other) {
  return new ForeignWebEngineWebAuthUxRequest(*other);
}
