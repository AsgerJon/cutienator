//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxmlQml/6.12.0/QtScxmlQml/private/eventconnection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxmlQml/6.12.0/QtScxmlQml/private/qscxmlqmlglobals_p.h>
#include <QtScxmlQml/QtScxmlQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxmlQml/6.12.0/QtScxmlQml/private/eventconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QScxmlEventForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventForeign22qt_qmlMarker_anonymousEv(
    QScxmlEventForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QScxmlEventForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventForeign20qt_qmlMarker_foreignEv(
    QScxmlEventForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QScxmlEventForeign::~QScxmlEventForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlEventForeignD1Ev(QScxmlEventForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlEventForeign::QScxmlEventForeign()
extern "C" Q_DECL_EXPORT
QScxmlEventForeign *ritual_ZN18QScxmlEventForeignC1Ev() {
  return new QScxmlEventForeign();
}

//  QScxmlEventForeign::QScxmlEventForeign(const QScxmlEventForeign &other)
extern "C" Q_DECL_EXPORT
QScxmlEventForeign *ritual_ZN18QScxmlEventForeignC1ERKS_(
    const QScxmlEventForeign *other) {
  return new QScxmlEventForeign(*other);
}
