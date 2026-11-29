//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUlongForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlUlongForeign20qt_qmlMarker_foreignEv(
    QQmlUlongForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUlongForeign::~QQmlUlongForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlUlongForeignD1Ev(QQmlUlongForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUlongForeign::QQmlUlongForeign()
extern "C" Q_DECL_EXPORT
QQmlUlongForeign *ritual_ZN16QQmlUlongForeignC1Ev() {
  return new QQmlUlongForeign();
}

//  QQmlUlongForeign::QQmlUlongForeign(const QQmlUlongForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUlongForeign *ritual_ZN16QQmlUlongForeignC1ERKS_(
    const QQmlUlongForeign *other) {
  return new QQmlUlongForeign(*other);
}
