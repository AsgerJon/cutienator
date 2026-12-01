//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickPath::AttributePoint::AttributePoint()
extern "C" Q_DECL_EXPORT
QQuickPath::AttributePoint *ritual_ZN10QQuickPath14AttributePointC1Ev() {
  return new QQuickPath::AttributePoint();
}

//  QQuickPath::AttributePoint::AttributePoint(const AttributePoint &other)
extern "C" Q_DECL_EXPORT
QQuickPath::AttributePoint *ritual_ZN10QQuickPath14AttributePointC1ERKS0_(
    const QQuickPath::AttributePoint *other) {
  return new QQuickPath::AttributePoint(*other);
}

//  AttributePoint &QQuickPath::AttributePoint::operator=(const
//      AttributePoint &other)
extern "C" Q_DECL_EXPORT
QQuickPath::AttributePoint *ritual_ZN10QQuickPath14AttributePointaSERKS0_(
    QQuickPath::AttributePoint *self,
    const QQuickPath::AttributePoint *other) {
  return &(self->operator=(*other));
}

//  reads the data member qreal QQuickPath::AttributePoint::percent
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickPath14AttributePoint7percent(
    QQuickPath::AttributePoint *self) {
  return self->percent;
}

//  writes the data member qreal QQuickPath::AttributePoint::percent
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickPath14AttributePoint7percent(
    QQuickPath::AttributePoint *self,
    qreal value) {
  self->percent = value;
}

//  reads the data member qreal QQuickPath::AttributePoint::scale
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickPath14AttributePoint5scale(
    QQuickPath::AttributePoint *self) {
  return self->scale;
}

//  writes the data member qreal QQuickPath::AttributePoint::scale
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickPath14AttributePoint5scale(
    QQuickPath::AttributePoint *self,
    qreal value) {
  self->scale = value;
}

//  reads the data member qreal QQuickPath::AttributePoint::origpercent
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickPath14AttributePoint11origpercent(
    QQuickPath::AttributePoint *self) {
  return self->origpercent;
}

//  writes the data member qreal QQuickPath::AttributePoint::origpercent
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickPath14AttributePoint11origpercent(
    QQuickPath::AttributePoint *self,
    qreal value) {
  self->origpercent = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
