//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineContextMenuRequest::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN34ForeignWebEngineContextMenuRequest20qt_qmlMarker_foreignEv(
    ForeignWebEngineContextMenuRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  void ForeignWebEngineContextMenuRequest::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN34ForeignWebEngineContextMenuRequest24qt_qmlMarker_uncreatableEv(
    ForeignWebEngineContextMenuRequest *self) {
  self->qt_qmlMarker_uncreatable();
}

//  ForeignWebEngineContextMenuRequest::~ForeignWebEngineContextMenuRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN34ForeignWebEngineContextMenuRequestD1Ev(
    ForeignWebEngineContextMenuRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineContextMenuRequest::ForeignWebEngineContextMenuRequest()
extern "C" Q_DECL_EXPORT
ForeignWebEngineContextMenuRequest *ritual_ZN34ForeignWebEngineContextMenuRequestC1Ev() {
  return new ForeignWebEngineContextMenuRequest();
}

//  ForeignWebEngineContextMenuRequest::ForeignWebEngineContextMenuRequest(co
//      nst ForeignWebEngineContextMenuRequest &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineContextMenuRequest *ritual_ZN34ForeignWebEngineContextMenuRequestC1ERKS_(
    const ForeignWebEngineContextMenuRequest *other) {
  return new ForeignWebEngineContextMenuRequest(*other);
}
