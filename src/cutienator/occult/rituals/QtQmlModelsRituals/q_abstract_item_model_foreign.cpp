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

//  void QAbstractItemModelForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelForeign20qt_qmlMarker_foreignEv(
    QAbstractItemModelForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAbstractItemModelForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelForeign24qt_qmlMarker_uncreatableEv(
    QAbstractItemModelForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QAbstractItemModelForeign::~QAbstractItemModelForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractItemModelForeignD1Ev(
    QAbstractItemModelForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)

//  QAbstractItemModelForeign::QAbstractItemModelForeign()
extern "C" Q_DECL_EXPORT
QAbstractItemModelForeign *ritual_ZN25QAbstractItemModelForeignC1Ev() {
  return new QAbstractItemModelForeign();
}

//  QAbstractItemModelForeign::QAbstractItemModelForeign(const
//      QAbstractItemModelForeign &other)
extern "C" Q_DECL_EXPORT
QAbstractItemModelForeign *ritual_ZN25QAbstractItemModelForeignC1ERKS_(
    const QAbstractItemModelForeign *other) {
  return new QAbstractItemModelForeign(*other);
}

#endif  // QT_CONFIG(itemmodel)
