//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlmodelsmodule_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(itemmodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlmodelsmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractListModelForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractListModelForeign20qt_qmlMarker_foreignEv(
    QAbstractListModelForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAbstractListModelForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractListModelForeign24qt_qmlMarker_uncreatableEv(
    QAbstractListModelForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QAbstractListModelForeign::~QAbstractListModelForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractListModelForeignD1Ev(
    QAbstractListModelForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)

//  QAbstractListModelForeign::QAbstractListModelForeign()
extern "C" Q_DECL_EXPORT
QAbstractListModelForeign *ritual_ZN25QAbstractListModelForeignC1Ev() {
  return new QAbstractListModelForeign();
}

//  QAbstractListModelForeign::QAbstractListModelForeign(const
//      QAbstractListModelForeign &other)
extern "C" Q_DECL_EXPORT
QAbstractListModelForeign *ritual_ZN25QAbstractListModelForeignC1ERKS_(
    const QAbstractListModelForeign *other) {
  return new QAbstractListModelForeign(*other);
}

#endif  // QT_CONFIG(itemmodel)
