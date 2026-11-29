//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQVariantMapForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQVariantMapForeign22qt_qmlMarker_anonymousEv(
    QQmlQVariantMapForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQVariantMapForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQVariantMapForeign20qt_qmlMarker_foreignEv(
    QQmlQVariantMapForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQVariantMapForeign::~QQmlQVariantMapForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlQVariantMapForeignD1Ev(QQmlQVariantMapForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQVariantMapForeign::QQmlQVariantMapForeign()
extern "C" Q_DECL_EXPORT
QQmlQVariantMapForeign *ritual_ZN22QQmlQVariantMapForeignC1Ev() {
  return new QQmlQVariantMapForeign();
}

//  QQmlQVariantMapForeign::QQmlQVariantMapForeign(const
//      QQmlQVariantMapForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQVariantMapForeign *ritual_ZN22QQmlQVariantMapForeignC1ERKS_(
    const QQmlQVariantMapForeign *other) {
  return new QQmlQVariantMapForeign(*other);
}
