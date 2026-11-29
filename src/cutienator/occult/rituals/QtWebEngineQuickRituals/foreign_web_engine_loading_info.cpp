//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineLoadingInfo::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN27ForeignWebEngineLoadingInfo20qt_qmlMarker_foreignEv(
    ForeignWebEngineLoadingInfo *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineLoadingInfo::~ForeignWebEngineLoadingInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN27ForeignWebEngineLoadingInfoD1Ev(
    ForeignWebEngineLoadingInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineLoadingInfo::ForeignWebEngineLoadingInfo()
extern "C" Q_DECL_EXPORT
ForeignWebEngineLoadingInfo *ritual_ZN27ForeignWebEngineLoadingInfoC1Ev() {
  return new ForeignWebEngineLoadingInfo();
}

//  ForeignWebEngineLoadingInfo::ForeignWebEngineLoadingInfo(const
//      ForeignWebEngineLoadingInfo &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineLoadingInfo *ritual_ZN27ForeignWebEngineLoadingInfoC1ERKS_(
    const ForeignWebEngineLoadingInfo *other) {
  return new ForeignWebEngineLoadingInfo(*other);
}
