//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQVariantHashForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQVariantHashForeign22qt_qmlMarker_anonymousEv(
    QQmlQVariantHashForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQVariantHashForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQVariantHashForeign20qt_qmlMarker_foreignEv(
    QQmlQVariantHashForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQVariantHashForeign::~QQmlQVariantHashForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQVariantHashForeignD1Ev(QQmlQVariantHashForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQVariantHashForeign::QQmlQVariantHashForeign()
extern "C" Q_DECL_EXPORT
QQmlQVariantHashForeign *ritual_ZN23QQmlQVariantHashForeignC1Ev() {
  return new QQmlQVariantHashForeign();
}

//  QQmlQVariantHashForeign::QQmlQVariantHashForeign(const
//      QQmlQVariantHashForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQVariantHashForeign *ritual_ZN23QQmlQVariantHashForeignC1ERKS_(
    const QQmlQVariantHashForeign *other) {
  return new QQmlQVariantHashForeign(*other);
}
