//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickforeignutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QStyleHintsForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleHintsForeign20qt_qmlMarker_foreignEv(
    QStyleHintsForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QStyleHintsForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleHintsForeign22qt_qmlMarker_anonymousEv(
    QStyleHintsForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  QStyleHintsForeign::~QStyleHintsForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleHintsForeignD1Ev(QStyleHintsForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStyleHintsForeign::QStyleHintsForeign()
extern "C" Q_DECL_EXPORT
QStyleHintsForeign *ritual_ZN18QStyleHintsForeignC1Ev() {
  return new QStyleHintsForeign();
}

//  QStyleHintsForeign::QStyleHintsForeign(const QStyleHintsForeign &other)
extern "C" Q_DECL_EXPORT
QStyleHintsForeign *ritual_ZN18QStyleHintsForeignC1ERKS_(
    const QStyleHintsForeign *other) {
  return new QStyleHintsForeign(*other);
}
