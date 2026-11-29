//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQuint32Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlQuint32Foreign20qt_qmlMarker_foreignEv(
    QQmlQuint32Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQuint32Foreign::~QQmlQuint32Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlQuint32ForeignD1Ev(QQmlQuint32Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQuint32Foreign::QQmlQuint32Foreign()
extern "C" Q_DECL_EXPORT
QQmlQuint32Foreign *ritual_ZN18QQmlQuint32ForeignC1Ev() {
  return new QQmlQuint32Foreign();
}

//  QQmlQuint32Foreign::QQmlQuint32Foreign(const QQmlQuint32Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlQuint32Foreign *ritual_ZN18QQmlQuint32ForeignC1ERKS_(
    const QQmlQuint32Foreign *other) {
  return new QQmlQuint32Foreign(*other);
}
