//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQByteArrayListForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlQByteArrayListForeign22qt_qmlMarker_anonymousEv(
    QQmlQByteArrayListForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQByteArrayListForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlQByteArrayListForeign20qt_qmlMarker_foreignEv(
    QQmlQByteArrayListForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlQByteArrayListForeign::qt_qmlMarker_sequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlQByteArrayListForeign21qt_qmlMarker_sequenceEv(
    QQmlQByteArrayListForeign *self) {
  self->qt_qmlMarker_sequence();
}

//  QQmlQByteArrayListForeign::~QQmlQByteArrayListForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlQByteArrayListForeignD1Ev(
    QQmlQByteArrayListForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQByteArrayListForeign::QQmlQByteArrayListForeign()
extern "C" Q_DECL_EXPORT
QQmlQByteArrayListForeign *ritual_ZN25QQmlQByteArrayListForeignC1Ev() {
  return new QQmlQByteArrayListForeign();
}

//  QQmlQByteArrayListForeign::QQmlQByteArrayListForeign(const
//      QQmlQByteArrayListForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQByteArrayListForeign *ritual_ZN25QQmlQByteArrayListForeignC1ERKS_(
    const QQmlQByteArrayListForeign *other) {
  return new QQmlQByteArrayListForeign(*other);
}
