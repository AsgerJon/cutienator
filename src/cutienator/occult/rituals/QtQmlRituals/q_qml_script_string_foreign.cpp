//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlScriptStringForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlScriptStringForeign22qt_qmlMarker_anonymousEv(
    QQmlScriptStringForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlScriptStringForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlScriptStringForeign20qt_qmlMarker_foreignEv(
    QQmlScriptStringForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlScriptStringForeign::~QQmlScriptStringForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlScriptStringForeignD1Ev(QQmlScriptStringForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlScriptStringForeign::QQmlScriptStringForeign()
extern "C" Q_DECL_EXPORT
QQmlScriptStringForeign *ritual_ZN23QQmlScriptStringForeignC1Ev() {
  return new QQmlScriptStringForeign();
}

//  QQmlScriptStringForeign::QQmlScriptStringForeign(const
//      QQmlScriptStringForeign &other)
extern "C" Q_DECL_EXPORT
QQmlScriptStringForeign *ritual_ZN23QQmlScriptStringForeignC1ERKS_(
    const QQmlScriptStringForeign *other) {
  return new QQmlScriptStringForeign(*other);
}
