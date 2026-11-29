//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQVariantListForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQVariantListForeign22qt_qmlMarker_anonymousEv(
    QQmlQVariantListForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQVariantListForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQVariantListForeign20qt_qmlMarker_foreignEv(
    QQmlQVariantListForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlQVariantListForeign::qt_qmlMarker_sequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQVariantListForeign21qt_qmlMarker_sequenceEv(
    QQmlQVariantListForeign *self) {
  self->qt_qmlMarker_sequence();
}

//  QQmlQVariantListForeign::~QQmlQVariantListForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlQVariantListForeignD1Ev(QQmlQVariantListForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQVariantListForeign::QQmlQVariantListForeign()
extern "C" Q_DECL_EXPORT
QQmlQVariantListForeign *ritual_ZN23QQmlQVariantListForeignC1Ev() {
  return new QQmlQVariantListForeign();
}

//  QQmlQVariantListForeign::QQmlQVariantListForeign(const
//      QQmlQVariantListForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQVariantListForeign *ritual_ZN23QQmlQVariantListForeignC1ERKS_(
    const QQmlQVariantListForeign *other) {
  return new QQmlQVariantListForeign(*other);
}
