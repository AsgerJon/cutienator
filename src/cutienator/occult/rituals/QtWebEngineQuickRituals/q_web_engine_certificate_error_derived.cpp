//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineQui
//  ck/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qtwebenginequickglobal_p.h>
#include <QtWebEngineQuick/QtWebEngineQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWebEngineCertificateErrorDerived::~QWebEngineCertificateErrorDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QWebEngineCertificateErrorDerivedD1Ev(
    QWebEngineCertificateErrorDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEngineCertificateErrorDerived::QWebEngineCertificateErrorDerived()
extern "C" Q_DECL_EXPORT
QWebEngineCertificateErrorDerived *ritual_ZN33QWebEngineCertificateErrorDerivedC1Ev() {
  return new QWebEngineCertificateErrorDerived();
}

//  QWebEngineCertificateErrorDerived::QWebEngineCertificateErrorDerived(cons
//      t QWebEngineCertificateErrorDerived &other)
extern "C" Q_DECL_EXPORT
QWebEngineCertificateErrorDerived *ritual_ZN33QWebEngineCertificateErrorDerivedC1ERKS_(
    const QWebEngineCertificateErrorDerived *other) {
  return new QWebEngineCertificateErrorDerived(*other);
}
