//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlDoubleForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDoubleForeign20qt_qmlMarker_foreignEv(
    QQmlDoubleForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlDoubleForeign::~QQmlDoubleForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDoubleForeignD1Ev(QQmlDoubleForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlDoubleForeign::QQmlDoubleForeign()
extern "C" Q_DECL_EXPORT
QQmlDoubleForeign *ritual_ZN17QQmlDoubleForeignC1Ev() {
  return new QQmlDoubleForeign();
}

//  QQmlDoubleForeign::QQmlDoubleForeign(const QQmlDoubleForeign &other)
extern "C" Q_DECL_EXPORT
QQmlDoubleForeign *ritual_ZN17QQmlDoubleForeignC1ERKS_(
    const QQmlDoubleForeign *other) {
  return new QQmlDoubleForeign(*other);
}
