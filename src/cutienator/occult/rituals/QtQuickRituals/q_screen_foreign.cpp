//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QScreenForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenForeign20qt_qmlMarker_foreignEv(
    QScreenForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QScreenForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenForeign22qt_qmlMarker_anonymousEv(
    QScreenForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  QScreenForeign::~QScreenForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenForeignD1Ev(QScreenForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScreenForeign::QScreenForeign()
extern "C" Q_DECL_EXPORT
QScreenForeign *ritual_ZN14QScreenForeignC1Ev() {
  return new QScreenForeign();
}

//  QScreenForeign::QScreenForeign(const QScreenForeign &other)
extern "C" Q_DECL_EXPORT
QScreenForeign *ritual_ZN14QScreenForeignC1ERKS_(
    const QScreenForeign *other) {
  return new QScreenForeign(*other);
}
