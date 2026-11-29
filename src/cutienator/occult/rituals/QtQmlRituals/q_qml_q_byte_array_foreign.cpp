//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQByteArrayForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQByteArrayForeign22qt_qmlMarker_anonymousEv(
    QQmlQByteArrayForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQByteArrayForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQByteArrayForeign20qt_qmlMarker_foreignEv(
    QQmlQByteArrayForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQByteArrayForeign::~QQmlQByteArrayForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlQByteArrayForeignD1Ev(QQmlQByteArrayForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQByteArrayForeign::QQmlQByteArrayForeign()
extern "C" Q_DECL_EXPORT
QQmlQByteArrayForeign *ritual_ZN21QQmlQByteArrayForeignC1Ev() {
  return new QQmlQByteArrayForeign();
}

//  QQmlQByteArrayForeign::QQmlQByteArrayForeign(const QQmlQByteArrayForeign
//      &other)
extern "C" Q_DECL_EXPORT
QQmlQByteArrayForeign *ritual_ZN21QQmlQByteArrayForeignC1ERKS_(
    const QQmlQByteArrayForeign *other) {
  return new QQmlQByteArrayForeign(*other);
}
