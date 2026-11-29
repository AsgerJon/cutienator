//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEnginePermissionDerived::~QWebEnginePermissionDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QWebEnginePermissionDerivedD1Ev(
    QWebEnginePermissionDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEnginePermissionDerived::QWebEnginePermissionDerived()
extern "C" Q_DECL_EXPORT
QWebEnginePermissionDerived *ritual_ZN27QWebEnginePermissionDerivedC1Ev() {
  return new QWebEnginePermissionDerived();
}

//  QWebEnginePermissionDerived::QWebEnginePermissionDerived(const
//      QWebEnginePermissionDerived &other)
extern "C" Q_DECL_EXPORT
QWebEnginePermissionDerived *ritual_ZN27QWebEnginePermissionDerivedC1ERKS_(
    const QWebEnginePermissionDerived *other) {
  return new QWebEnginePermissionDerived(*other);
}
