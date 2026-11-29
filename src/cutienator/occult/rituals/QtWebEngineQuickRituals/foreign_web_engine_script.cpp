//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineScript::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22ForeignWebEngineScript20qt_qmlMarker_foreignEv(
    ForeignWebEngineScript *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineScript::~ForeignWebEngineScript()
extern "C" Q_DECL_EXPORT
void ritual_ZN22ForeignWebEngineScriptD1Ev(ForeignWebEngineScript *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineScript::ForeignWebEngineScript()
extern "C" Q_DECL_EXPORT
ForeignWebEngineScript *ritual_ZN22ForeignWebEngineScriptC1Ev() {
  return new ForeignWebEngineScript();
}

//  ForeignWebEngineScript::ForeignWebEngineScript(const
//      ForeignWebEngineScript &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineScript *ritual_ZN22ForeignWebEngineScriptC1ERKS_(
    const ForeignWebEngineScript *other) {
  return new ForeignWebEngineScript(*other);
}
