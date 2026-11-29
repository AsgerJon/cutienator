//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlbuiltins_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlQuint8Foreign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQuint8Foreign22qt_qmlMarker_anonymousEv(
    QQmlQuint8Foreign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlQuint8Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQuint8Foreign20qt_qmlMarker_foreignEv(
    QQmlQuint8Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQmlQuint8Foreign::~QQmlQuint8Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlQuint8ForeignD1Ev(QQmlQuint8Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlQuint8Foreign::QQmlQuint8Foreign()
extern "C" Q_DECL_EXPORT
QQmlQuint8Foreign *ritual_ZN17QQmlQuint8ForeignC1Ev() {
  return new QQmlQuint8Foreign();
}

//  QQmlQuint8Foreign::QQmlQuint8Foreign(const QQmlQuint8Foreign &other)
extern "C" Q_DECL_EXPORT
QQmlQuint8Foreign *ritual_ZN17QQmlQuint8ForeignC1ERKS_(
    const QQmlQuint8Foreign *other) {
  return new QQmlQuint8Foreign(*other);
}
