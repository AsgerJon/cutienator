//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>
#include <QtCore/QBluetoothPermission>

//  QBluetoothPermission::U::U()
extern "C" Q_DECL_EXPORT
QBluetoothPermission::U *ritual_ZN20QBluetoothPermission1UC1Ev() {
  return new QBluetoothPermission::U();
}

//  QBluetoothPermission::U::U(ShortData _data)
extern "C" Q_DECL_EXPORT
QBluetoothPermission::U *ritual_ZN20QBluetoothPermission1UC1ENS_9ShortDataE(
    const QBluetoothPermission::ShortData *_data) {
  return new QBluetoothPermission::U(*_data);
}

//  QBluetoothPermission::U::U(QBluetoothPermissionPrivate *_d)
extern "C" Q_DECL_EXPORT
QBluetoothPermission::U *ritual_ZN20QBluetoothPermission1UC1EP27QBluetoothPermissionPrivate(
    QBluetoothPermissionPrivate *_d) {
  return new QBluetoothPermission::U(_d);
}

//  reads the data member QBluetoothPermissionPrivate *
//      QBluetoothPermission::U::d
extern "C" Q_DECL_EXPORT
QBluetoothPermissionPrivate *ritual_get_20QBluetoothPermission1U1d(
    QBluetoothPermission::U *self) {
  return self->d;
}

//  writes the data member QBluetoothPermissionPrivate *
//      QBluetoothPermission::U::d
extern "C" Q_DECL_EXPORT
void ritual_set_20QBluetoothPermission1U1d(
    QBluetoothPermission::U *self,
    QBluetoothPermissionPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
