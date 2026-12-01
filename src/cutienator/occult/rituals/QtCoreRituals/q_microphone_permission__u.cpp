//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QMicrophonePermission::U::U()
extern "C" Q_DECL_EXPORT
QMicrophonePermission::U *ritual_ZN21QMicrophonePermission1UC1Ev() {
  return new QMicrophonePermission::U();
}

//  QMicrophonePermission::U::U(ShortData _data)
extern "C" Q_DECL_EXPORT
QMicrophonePermission::U *ritual_ZN21QMicrophonePermission1UC1ENS_9ShortDataE(
    const QMicrophonePermission::ShortData *_data) {
  return new QMicrophonePermission::U(*_data);
}

//  QMicrophonePermission::U::U(QMicrophonePermissionPrivate *_d)
extern "C" Q_DECL_EXPORT
QMicrophonePermission::U *ritual_ZN21QMicrophonePermission1UC1EP28QMicrophonePermissionPrivate(
    QMicrophonePermissionPrivate *_d) {
  return new QMicrophonePermission::U(_d);
}

//  reads the data member QMicrophonePermissionPrivate *
//      QMicrophonePermission::U::d
extern "C" Q_DECL_EXPORT
QMicrophonePermissionPrivate *ritual_get_21QMicrophonePermission1U1d(
    QMicrophonePermission::U *self) {
  return self->d;
}

//  writes the data member QMicrophonePermissionPrivate *
//      QMicrophonePermission::U::d
extern "C" Q_DECL_EXPORT
void ritual_set_21QMicrophonePermission1U1d(
    QMicrophonePermission::U *self,
    QMicrophonePermissionPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
