//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstyperesolver_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstyperesolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSTypeResolverDependencies::~QQmlJSTypeResolverDependencies()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQmlJSTypeResolverDependenciesD1Ev(
    QQmlJSTypeResolverDependencies *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies()
extern "C" Q_DECL_EXPORT
QQmlJSTypeResolverDependencies *ritual_ZN30QQmlJSTypeResolverDependenciesC1Ev() {
  return new QQmlJSTypeResolverDependencies();
}

//  QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies(const
//      QQmlJSTypeResolverDependencies &other)
extern "C" Q_DECL_EXPORT
QQmlJSTypeResolverDependencies *ritual_ZN30QQmlJSTypeResolverDependenciesC1ERKS_(
    const QQmlJSTypeResolverDependencies *other) {
  return new QQmlJSTypeResolverDependencies(*other);
}
