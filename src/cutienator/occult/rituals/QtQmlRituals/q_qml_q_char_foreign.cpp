//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQCharForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQCharForeign22qt_qmlMarker_anonymousEv(
    QQmlQCharForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQCharForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQCharForeign20qt_qmlMarker_foreignEv(
    QQmlQCharForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQCharForeign::~QQmlQCharForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlQCharForeignD1Ev(QQmlQCharForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQCharForeign::QQmlQCharForeign()
extern "C" Q_DECL_EXPORT
QQmlQCharForeign *ritual_ZN16QQmlQCharForeignC1Ev() {
  return new QQmlQCharForeign();
}

//  QQmlQCharForeign::QQmlQCharForeign(const QQmlQCharForeign &other)
extern "C" Q_DECL_EXPORT
QQmlQCharForeign *ritual_ZN16QQmlQCharForeignC1ERKS_(
    const QQmlQCharForeign *other) {
  return new QQmlQCharForeign(*other);
}
