//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdeliveryagent_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickdeliveryagent_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickPointingDeviceExtra::~QQuickPointingDeviceExtra()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickPointingDeviceExtraD1Ev(
    QQuickPointingDeviceExtra *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  QQuickPointingDeviceExtra::QQuickPointingDeviceExtra()
extern "C" Q_DECL_EXPORT
QQuickPointingDeviceExtra *ritual_ZN25QQuickPointingDeviceExtraC1Ev() {
  return new QQuickPointingDeviceExtra();
}

//  QQuickPointingDeviceExtra::QQuickPointingDeviceExtra(const
//      QQuickPointingDeviceExtra &other)
extern "C" Q_DECL_EXPORT
QQuickPointingDeviceExtra *ritual_ZN25QQuickPointingDeviceExtraC1ERKS_(
    const QQuickPointingDeviceExtra *other) {
  return new QQuickPointingDeviceExtra(*other);
}

//  reads the data member QList<QObject *>
//      QQuickPointingDeviceExtra::deliveryTargets
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_25QQuickPointingDeviceExtra15deliveryTargets(
    QQuickPointingDeviceExtra *self) {
  return &self->deliveryTargets;
}

//  writes the data member QList<QObject *>
//      QQuickPointingDeviceExtra::deliveryTargets
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickPointingDeviceExtra15deliveryTargets(
    QQuickPointingDeviceExtra *self,
    const QList<QObject *> *value) {
  self->deliveryTargets = *value;
}
