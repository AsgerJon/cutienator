//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickPathData::~QQuickPathData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathDataD1Ev(QQuickPathData *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QQuickPathData::QQuickPathData()
extern "C" Q_DECL_EXPORT
QQuickPathData *ritual_ZN14QQuickPathDataC1Ev() {
  return new QQuickPathData();
}

//  QQuickPathData::QQuickPathData(const QQuickPathData &other)
extern "C" Q_DECL_EXPORT
QQuickPathData *ritual_ZN14QQuickPathDataC1ERKS_(
    const QQuickPathData *other) {
  return new QQuickPathData(*other);
}

//  reads the data member int QQuickPathData::index
extern "C" Q_DECL_EXPORT
int ritual_get_14QQuickPathData5index(QQuickPathData *self) {
  return self->index;
}

//  writes the data member int QQuickPathData::index
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathData5index(QQuickPathData *self, int value) {
  self->index = value;
}

//  reads the data member QPointF QQuickPathData::endPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_14QQuickPathData8endPoint(QQuickPathData *self) {
  return &self->endPoint;
}

//  writes the data member QPointF QQuickPathData::endPoint
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathData8endPoint(
    QQuickPathData *self,
    const QPointF *value) {
  self->endPoint = *value;
}

//  reads the data member QList<QQuickCurve *> QQuickPathData::curves
extern "C" Q_DECL_EXPORT
QList<QQuickCurve *> *ritual_get_14QQuickPathData6curves(
    QQuickPathData *self) {
  return &self->curves;
}

//  writes the data member QList<QQuickCurve *> QQuickPathData::curves
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathData6curves(
    QQuickPathData *self,
    const QList<QQuickCurve *> *value) {
  self->curves = *value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  the QMetaType of QQuickPathData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPathData() {
  return new QMetaType(QMetaType::fromType<QQuickPathData>());
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
