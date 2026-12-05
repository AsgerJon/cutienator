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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  QList<QQuickPath::AttributePoint>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickPath::AttributePoint> *ritual_list_make_QQuickPath__AttributePoint() {
  return new QList<QQuickPath::AttributePoint>();
}

//  void QList<QQuickPath::AttributePoint>::append(const
//      QQuickPath::AttributePoint &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickPath__AttributePoint(
    QList<QQuickPath::AttributePoint> *self,
    const QQuickPath::AttributePoint *element) {
  self->append(*element);
}

//  qsizetype QList<QQuickPath::AttributePoint>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickPath__AttributePoint(
    const QList<QQuickPath::AttributePoint> *self) {
  return self->size();
}

//  const QQuickPath::AttributePoint
//      &QList<QQuickPath::AttributePoint>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickPath::AttributePoint *ritual_list_at_QQuickPath__AttributePoint(
    const QList<QQuickPath::AttributePoint> *self,
    long long index) {
  return new QQuickPath::AttributePoint(self->at(index));
}

//  QList<QQuickPath::AttributePoint>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickPath__AttributePoint(
    QList<QQuickPath::AttributePoint> *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  QQuickPath::AttributePoint::~AttributePoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickPath14AttributePointD1Ev(
    QQuickPath::AttributePoint *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
