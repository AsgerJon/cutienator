//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QCameraPermission::U::U()
extern "C" Q_DECL_EXPORT
QCameraPermission::U *ritual_ZN17QCameraPermission1UC1Ev() {
  return new QCameraPermission::U();
}

//  QCameraPermission::U::U(ShortData _data)
extern "C" Q_DECL_EXPORT
QCameraPermission::U *ritual_ZN17QCameraPermission1UC1ENS_9ShortDataE(
    const QCameraPermission::ShortData *_data) {
  return new QCameraPermission::U(*_data);
}

//  QCameraPermission::U::U(QCameraPermissionPrivate *_d)
extern "C" Q_DECL_EXPORT
QCameraPermission::U *ritual_ZN17QCameraPermission1UC1EP24QCameraPermissionPrivate(
    QCameraPermissionPrivate *_d) {
  return new QCameraPermission::U(_d);
}

//  reads the data member QCameraPermissionPrivate * QCameraPermission::U::d
extern "C" Q_DECL_EXPORT
QCameraPermissionPrivate *ritual_get_17QCameraPermission1U1d(
    QCameraPermission::U *self) {
  return self->d;
}

//  writes the data member QCameraPermissionPrivate * QCameraPermission::U::d
extern "C" Q_DECL_EXPORT
void ritual_set_17QCameraPermission1U1d(
    QCameraPermission::U *self,
    QCameraPermissionPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
