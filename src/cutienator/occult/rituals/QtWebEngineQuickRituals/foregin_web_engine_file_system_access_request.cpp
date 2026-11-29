//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeginWebEngineFileSystemAccessRequest::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN39ForeginWebEngineFileSystemAccessRequest20qt_qmlMarker_foreignEv(
    ForeginWebEngineFileSystemAccessRequest *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeginWebEngineFileSystemAccessRequest::~ForeginWebEngineFileSystemAcces
//      sRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN39ForeginWebEngineFileSystemAccessRequestD1Ev(
    ForeginWebEngineFileSystemAccessRequest *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  ForeginWebEngineFileSystemAccessRequest::ForeginWebEngineFileSystemAccess
//      Request()
extern "C" Q_DECL_EXPORT
ForeginWebEngineFileSystemAccessRequest *ritual_ZN39ForeginWebEngineFileSystemAccessRequestC1Ev() {
  return new ForeginWebEngineFileSystemAccessRequest();
}

//  ForeginWebEngineFileSystemAccessRequest::ForeginWebEngineFileSystemAccess
//      Request(const ForeginWebEngineFileSystemAccessRequest &other)
extern "C" Q_DECL_EXPORT
ForeginWebEngineFileSystemAccessRequest *ritual_ZN39ForeginWebEngineFileSystemAccessRequestC1ERKS_(
    const ForeginWebEngineFileSystemAccessRequest *other) {
  return new ForeginWebEngineFileSystemAccessRequest(*other);
}
