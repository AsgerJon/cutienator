//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineDesktopMediaRequest::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN35ForeignWebEngineDesktopMediaRequest20qt_qmlMarker_foreignEv(
    ForeignWebEngineDesktopMediaRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineDesktopMediaRequest::~ForeignWebEngineDesktopMediaRequest
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35ForeignWebEngineDesktopMediaRequestD1Ev(
    ForeignWebEngineDesktopMediaRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeignWebEngineDesktopMediaRequest::ForeignWebEngineDesktopMediaRequest(
//      )
extern "C" Q_DECL_EXPORT
ForeignWebEngineDesktopMediaRequest *ritual_ZN35ForeignWebEngineDesktopMediaRequestC1Ev() {
  return new ForeignWebEngineDesktopMediaRequest();
}

//  ForeignWebEngineDesktopMediaRequest::ForeignWebEngineDesktopMediaRequest(
//      const ForeignWebEngineDesktopMediaRequest &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineDesktopMediaRequest *ritual_ZN35ForeignWebEngineDesktopMediaRequestC1ERKS_(
    const ForeignWebEngineDesktopMediaRequest *other) {
  return new ForeignWebEngineDesktopMediaRequest(*other);
}
