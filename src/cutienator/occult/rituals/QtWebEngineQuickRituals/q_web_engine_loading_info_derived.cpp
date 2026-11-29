//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEngineLoadingInfoDerived::~QWebEngineLoadingInfoDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineLoadingInfoDerivedD1Ev(
    QWebEngineLoadingInfoDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEngineLoadingInfoDerived::QWebEngineLoadingInfoDerived()
extern "C" Q_DECL_EXPORT
QWebEngineLoadingInfoDerived *ritual_ZN28QWebEngineLoadingInfoDerivedC1Ev() {
  return new QWebEngineLoadingInfoDerived();
}

//  QWebEngineLoadingInfoDerived::QWebEngineLoadingInfoDerived(const
//      QWebEngineLoadingInfoDerived &other)
extern "C" Q_DECL_EXPORT
QWebEngineLoadingInfoDerived *ritual_ZN28QWebEngineLoadingInfoDerivedC1ERKS_(
    const QWebEngineLoadingInfoDerived *other) {
  return new QWebEngineLoadingInfoDerived(*other);
}
