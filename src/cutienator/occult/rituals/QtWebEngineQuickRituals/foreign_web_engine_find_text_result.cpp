//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineFindTextResult::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN30ForeignWebEngineFindTextResult20qt_qmlMarker_foreignEv(
    ForeignWebEngineFindTextResult *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineFindTextResult::~ForeignWebEngineFindTextResult()
extern "C" Q_DECL_EXPORT
void ritual_ZN30ForeignWebEngineFindTextResultD1Ev(
    ForeignWebEngineFindTextResult *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineFindTextResult::ForeignWebEngineFindTextResult()
extern "C" Q_DECL_EXPORT
ForeignWebEngineFindTextResult *ritual_ZN30ForeignWebEngineFindTextResultC1Ev() {
  return new ForeignWebEngineFindTextResult();
}

//  ForeignWebEngineFindTextResult::ForeignWebEngineFindTextResult(const
//      ForeignWebEngineFindTextResult &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineFindTextResult *ritual_ZN30ForeignWebEngineFindTextResultC1ERKS_(
    const ForeignWebEngineFindTextResult *other) {
  return new ForeignWebEngineFindTextResult(*other);
}
