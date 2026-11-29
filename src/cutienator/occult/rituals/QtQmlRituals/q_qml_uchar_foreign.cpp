//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlUcharForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlUcharForeign20qt_qmlMarker_foreignEv(
    QQmlUcharForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlUcharForeign::~QQmlUcharForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlUcharForeignD1Ev(QQmlUcharForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlUcharForeign::QQmlUcharForeign()
extern "C" Q_DECL_EXPORT
QQmlUcharForeign *ritual_ZN16QQmlUcharForeignC1Ev() {
  return new QQmlUcharForeign();
}

//  QQmlUcharForeign::QQmlUcharForeign(const QQmlUcharForeign &other)
extern "C" Q_DECL_EXPORT
QQmlUcharForeign *ritual_ZN16QQmlUcharForeignC1ERKS_(
    const QQmlUcharForeign *other) {
  return new QQmlUcharForeign(*other);
}
