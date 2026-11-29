//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineCore/qtwebenginecoreglobal.h>
#include <QtWebEngineQuick/qtwebenginequickglobal.h>
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#if QT_CONFIG(webengine_extensions)
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void ForeignWebEngineExtensionInfo::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN29ForeignWebEngineExtensionInfo20qt_qmlMarker_foreignEv(
    ForeignWebEngineExtensionInfo *self) {
  self->qt_qmlMarker_foreign();
}

//  ForeignWebEngineExtensionInfo::~ForeignWebEngineExtensionInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN29ForeignWebEngineExtensionInfoD1Ev(
    ForeignWebEngineExtensionInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(webengine_extensions)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(webengine_extensions)

//  ForeignWebEngineExtensionInfo::ForeignWebEngineExtensionInfo()
extern "C" Q_DECL_EXPORT
ForeignWebEngineExtensionInfo *ritual_ZN29ForeignWebEngineExtensionInfoC1Ev() {
  return new ForeignWebEngineExtensionInfo();
}

//  ForeignWebEngineExtensionInfo::ForeignWebEngineExtensionInfo(const
//      ForeignWebEngineExtensionInfo &other)
extern "C" Q_DECL_EXPORT
ForeignWebEngineExtensionInfo *ritual_ZN29ForeignWebEngineExtensionInfoC1ERKS_(
    const ForeignWebEngineExtensionInfo *other) {
  return new ForeignWebEngineExtensionInfo(*other);
}

#endif  // QT_CONFIG(webengine_extensions)
