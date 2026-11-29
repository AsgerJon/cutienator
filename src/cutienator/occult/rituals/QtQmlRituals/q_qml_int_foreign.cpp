//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlIntForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlIntForeign20qt_qmlMarker_foreignEv(
    QQmlIntForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlIntForeign::~QQmlIntForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlIntForeignD1Ev(QQmlIntForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlIntForeign::QQmlIntForeign()
extern "C" Q_DECL_EXPORT
QQmlIntForeign *ritual_ZN14QQmlIntForeignC1Ev() {
  return new QQmlIntForeign();
}

//  QQmlIntForeign::QQmlIntForeign(const QQmlIntForeign &other)
extern "C" Q_DECL_EXPORT
QQmlIntForeign *ritual_ZN14QQmlIntForeignC1ERKS_(
    const QQmlIntForeign *other) {
  return new QQmlIntForeign(*other);
}
