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

//  void QModelIndexListForeign::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QModelIndexListForeign22qt_qmlMarker_anonymousEv(
    QModelIndexListForeign *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QModelIndexListForeign::qt_qmlMarker_sequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QModelIndexListForeign21qt_qmlMarker_sequenceEv(
    QModelIndexListForeign *self) {
  self->qt_qmlMarker_sequence();
}

//  void QModelIndexListForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QModelIndexListForeign20qt_qmlMarker_foreignEv(
    QModelIndexListForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QModelIndexListForeign::~QModelIndexListForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QModelIndexListForeignD1Ev(QModelIndexListForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_itemmodel)

//  QModelIndexListForeign::QModelIndexListForeign()
extern "C" Q_DECL_EXPORT
QModelIndexListForeign *ritual_ZN22QModelIndexListForeignC1Ev() {
  return new QModelIndexListForeign();
}

//  QModelIndexListForeign::QModelIndexListForeign(const
//      QModelIndexListForeign &other)
extern "C" Q_DECL_EXPORT
QModelIndexListForeign *ritual_ZN22QModelIndexListForeignC1ERKS_(
    const QModelIndexListForeign *other) {
  return new QModelIndexListForeign(*other);
}

#endif  // QT_CONFIG(qml_itemmodel)
