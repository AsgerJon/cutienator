//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineNavigationRequest::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN33ForeignWebEngineNavigationRequest20qt_qmlMarker_foreignEv(
    ForeignWebEngineNavigationRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  void ForeignWebEngineNavigationRequest::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN33ForeignWebEngineNavigationRequest24qt_qmlMarker_uncreatableEv(
    ForeignWebEngineNavigationRequest *self) {
  self->qt_qmlMarker_uncreatable();
}

//  ForeignWebEngineNavigationRequest::~ForeignWebEngineNavigationRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN33ForeignWebEngineNavigationRequestD1Ev(
    ForeignWebEngineNavigationRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineNavigationRequest::ForeignWebEngineNavigationRequest()
extern "C" Q_DECL_EXPORT
ForeignWebEngineNavigationRequest *ritual_ZN33ForeignWebEngineNavigationRequestC1Ev() {
  return new ForeignWebEngineNavigationRequest();
}

//  ForeignWebEngineNavigationRequest::ForeignWebEngineNavigationRequest(cons
//      t ForeignWebEngineNavigationRequest &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineNavigationRequest *ritual_ZN33ForeignWebEngineNavigationRequestC1ERKS_(
    const ForeignWebEngineNavigationRequest *other) {
  return new ForeignWebEngineNavigationRequest(*other);
}
