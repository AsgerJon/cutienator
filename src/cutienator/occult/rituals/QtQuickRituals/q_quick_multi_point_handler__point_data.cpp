//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickmultipointhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickmultipointhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickMultiPointHandler::PointData::PointData()
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandler::PointData *ritual_ZN23QQuickMultiPointHandler9PointDataC1Ev() {
  return new QQuickMultiPointHandler::PointData();
}

//  QQuickMultiPointHandler::PointData::PointData(quint64 id, qreal angle)
extern "C" Q_DECL_EXPORT
QQuickMultiPointHandler::PointData *ritual_ZN23QQuickMultiPointHandler9PointDataC1Eyd(
    quint64 id,
    qreal angle) {
  return new QQuickMultiPointHandler::PointData(id, angle);
}

//  reads the data member quint64 QQuickMultiPointHandler::PointData::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_23QQuickMultiPointHandler9PointData2id(
    QQuickMultiPointHandler::PointData *self) {
  return self->id;
}

//  writes the data member quint64 QQuickMultiPointHandler::PointData::id
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickMultiPointHandler9PointData2id(
    QQuickMultiPointHandler::PointData *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member qreal QQuickMultiPointHandler::PointData::angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QQuickMultiPointHandler9PointData5angle(
    QQuickMultiPointHandler::PointData *self) {
  return self->angle;
}

//  writes the data member qreal QQuickMultiPointHandler::PointData::angle
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickMultiPointHandler9PointData5angle(
    QQuickMultiPointHandler::PointData *self,
    qreal value) {
  self->angle = value;
}
