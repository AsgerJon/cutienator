//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlmodelindexvaluetype_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_itemmodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlmodelindexvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QItemSelectionForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QItemSelectionForeign22qt_qmlMarker_anonymousEv(
    QItemSelectionForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QItemSelectionForeign::qt_qmlMarker_sequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QItemSelectionForeign21qt_qmlMarker_sequenceEv(
    QItemSelectionForeign *self) {
  self->qt_qmlMarker_sequence();
}

//  void QItemSelectionForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QItemSelectionForeign20qt_qmlMarker_foreignEv(
    QItemSelectionForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QItemSelectionForeign::~QItemSelectionForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QItemSelectionForeignD1Ev(QItemSelectionForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_itemmodel)

//  QItemSelectionForeign::QItemSelectionForeign()
extern "C" Q_DECL_EXPORT
QItemSelectionForeign *ritual_ZN21QItemSelectionForeignC1Ev() {
  return new QItemSelectionForeign();
}

//  QItemSelectionForeign::QItemSelectionForeign(const QItemSelectionForeign
//      &other)
extern "C" Q_DECL_EXPORT
QItemSelectionForeign *ritual_ZN21QItemSelectionForeignC1ERKS_(
    const QItemSelectionForeign *other) {
  return new QItemSelectionForeign(*other);
}

#endif  // QT_CONFIG(qml_itemmodel)
