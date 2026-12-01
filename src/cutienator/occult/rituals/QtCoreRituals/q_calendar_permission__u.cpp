//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>
#include <QtCore/QCalendarPermission>

//  QCalendarPermission::U::U()
extern "C" Q_DECL_EXPORT
QCalendarPermission::U *ritual_ZN19QCalendarPermission1UC1Ev() {
  return new QCalendarPermission::U();
}

//  QCalendarPermission::U::U(ShortData _data)
extern "C" Q_DECL_EXPORT
QCalendarPermission::U *ritual_ZN19QCalendarPermission1UC1ENS_9ShortDataE(
    const QCalendarPermission::ShortData *_data) {
  return new QCalendarPermission::U(*_data);
}

//  QCalendarPermission::U::U(QCalendarPermissionPrivate *_d)
extern "C" Q_DECL_EXPORT
QCalendarPermission::U *ritual_ZN19QCalendarPermission1UC1EP26QCalendarPermissionPrivate(
    QCalendarPermissionPrivate *_d) {
  return new QCalendarPermission::U(_d);
}

//  reads the data member QCalendarPermissionPrivate *
//      QCalendarPermission::U::d
extern "C" Q_DECL_EXPORT
QCalendarPermissionPrivate *ritual_get_19QCalendarPermission1U1d(
    QCalendarPermission::U *self) {
  return self->d;
}

//  writes the data member QCalendarPermissionPrivate *
//      QCalendarPermission::U::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QCalendarPermission1U1d(
    QCalendarPermission::U *self,
    QCalendarPermissionPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
