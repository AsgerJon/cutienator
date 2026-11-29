//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QEventPointForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QEventPointForeign20qt_qmlMarker_foreignEv(
    QEventPointForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QEventPointForeign::~QEventPointForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QEventPointForeignD1Ev(QEventPointForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QEventPointForeign::QEventPointForeign()
extern "C" Q_DECL_EXPORT
QEventPointForeign *ritual_ZN18QEventPointForeignC1Ev() {
  return new QEventPointForeign();
}

//  QEventPointForeign::QEventPointForeign(const QEventPointForeign &other)
extern "C" Q_DECL_EXPORT
QEventPointForeign *ritual_ZN18QEventPointForeignC1ERKS_(
    const QEventPointForeign *other) {
  return new QEventPointForeign(*other);
}
