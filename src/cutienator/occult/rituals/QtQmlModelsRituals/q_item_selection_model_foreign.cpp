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

//  void QItemSelectionModelForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelForeign20qt_qmlMarker_foreignEv(
    QItemSelectionModelForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QItemSelectionModelForeign::~QItemSelectionModelForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelForeignD1Ev(
    QItemSelectionModelForeign *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)

//  QItemSelectionModelForeign::QItemSelectionModelForeign()
extern "C" Q_DECL_EXPORT
QItemSelectionModelForeign *ritual_ZN26QItemSelectionModelForeignC1Ev() {
  return new QItemSelectionModelForeign();
}

//  QItemSelectionModelForeign::QItemSelectionModelForeign(const
//      QItemSelectionModelForeign &other)
extern "C" Q_DECL_EXPORT
QItemSelectionModelForeign *ritual_ZN26QItemSelectionModelForeignC1ERKS_(
    const QItemSelectionModelForeign *other) {
  return new QItemSelectionModelForeign(*other);
}

#endif  // QT_CONFIG(itemmodel)
