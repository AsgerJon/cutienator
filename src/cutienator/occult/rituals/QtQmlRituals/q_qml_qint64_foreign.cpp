//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQint64Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQint64Foreign20qt_qmlMarker_foreignEv(
    QQmlQint64Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQint64Foreign::~QQmlQint64Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQint64ForeignD1Ev(QQmlQint64Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQint64Foreign::QQmlQint64Foreign()
extern "C" Q_DECL_EXPORT
QQmlQint64Foreign *ritual_ZN17QQmlQint64ForeignC1Ev() {
  return new QQmlQint64Foreign();
}

//  QQmlQint64Foreign::QQmlQint64Foreign(const QQmlQint64Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlQint64Foreign *ritual_ZN17QQmlQint64ForeignC1ERKS_(
    const QQmlQint64Foreign *other) {
  return new QQmlQint64Foreign(*other);
}
