//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineFullScreenRequest::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN33ForeignWebEngineFullScreenRequest20qt_qmlMarker_foreignEv(
    ForeignWebEngineFullScreenRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineFullScreenRequest::~ForeignWebEngineFullScreenRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN33ForeignWebEngineFullScreenRequestD1Ev(
    ForeignWebEngineFullScreenRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineFullScreenRequest::ForeignWebEngineFullScreenRequest()
extern "C" Q_DECL_EXPORT
ForeignWebEngineFullScreenRequest *ritual_ZN33ForeignWebEngineFullScreenRequestC1Ev() {
  return new ForeignWebEngineFullScreenRequest();
}

//  ForeignWebEngineFullScreenRequest::ForeignWebEngineFullScreenRequest(cons
//      t ForeignWebEngineFullScreenRequest &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineFullScreenRequest *ritual_ZN33ForeignWebEngineFullScreenRequestC1ERKS_(
    const ForeignWebEngineFullScreenRequest *other) {
  return new ForeignWebEngineFullScreenRequest(*other);
}
