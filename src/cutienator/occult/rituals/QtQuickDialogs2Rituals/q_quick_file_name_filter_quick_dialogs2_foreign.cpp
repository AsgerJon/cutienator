//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2/6.12.0/QtQuickDialogs2/private/qtquickdialogs2foreign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickDialogs2/6.12.0/QtQuickDialogs2/private/qtquickdialogs2global_p.h>
#include <QtQuickDialogs2/QtQuickDialogs2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2/6.12.0/QtQuickDialogs2/private/qtquickdialogs2foreign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickFileNameFilterQuickDialogs2Foreign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN40QQuickFileNameFilterQuickDialogs2Foreign22qt_qmlMarker_anonymousEv(
    QQuickFileNameFilterQuickDialogs2Foreign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQuickFileNameFilterQuickDialogs2Foreign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN40QQuickFileNameFilterQuickDialogs2Foreign20qt_qmlMarker_foreignEv(
    QQuickFileNameFilterQuickDialogs2Foreign *self) {
  self->qt_qmlMarker_foreign();
}

//  QQuickFileNameFilterQuickDialogs2Foreign::~QQuickFileNameFilterQuickDialo
//      gs2Foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN40QQuickFileNameFilterQuickDialogs2ForeignD1Ev(
    QQuickFileNameFilterQuickDialogs2Foreign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickFileNameFilterQuickDialogs2Foreign::QQuickFileNameFilterQuickDialog
//      s2Foreign()
extern "C" Q_DECL_EXPORT
QQuickFileNameFilterQuickDialogs2Foreign *ritual_ZN40QQuickFileNameFilterQuickDialogs2ForeignC1Ev() {
  return new QQuickFileNameFilterQuickDialogs2Foreign();
}

//  QQuickFileNameFilterQuickDialogs2Foreign::QQuickFileNameFilterQuickDialog
//      s2Foreign(const QQuickFileNameFilterQuickDialogs2Foreign &other)
extern "C" Q_DECL_EXPORT
QQuickFileNameFilterQuickDialogs2Foreign *ritual_ZN40QQuickFileNameFilterQuickDialogs2ForeignC1ERKS_(
    const QQuickFileNameFilterQuickDialogs2Foreign *other) {
  return new QQuickFileNameFilterQuickDialogs2Foreign(*other);
}
