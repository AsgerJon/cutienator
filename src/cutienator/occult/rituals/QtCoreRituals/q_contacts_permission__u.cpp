//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>
#include <QtCore/QContactsPermission>

//  QContactsPermission::U::U()
extern "C" Q_DECL_EXPORT
QContactsPermission::U *ritual_ZN19QContactsPermission1UC1Ev() {
  return new QContactsPermission::U();
}

//  QContactsPermission::U::U(ShortData _data)
extern "C" Q_DECL_EXPORT
QContactsPermission::U *ritual_ZN19QContactsPermission1UC1ENS_9ShortDataE(
    const QContactsPermission::ShortData *_data) {
  return new QContactsPermission::U(*_data);
}

//  QContactsPermission::U::U(QContactsPermissionPrivate *_d)
extern "C" Q_DECL_EXPORT
QContactsPermission::U *ritual_ZN19QContactsPermission1UC1EP26QContactsPermissionPrivate(
    QContactsPermissionPrivate *_d) {
  return new QContactsPermission::U(_d);
}

//  reads the data member QContactsPermissionPrivate *
//      QContactsPermission::U::d
extern "C" Q_DECL_EXPORT
QContactsPermissionPrivate *ritual_get_19QContactsPermission1U1d(
    QContactsPermission::U *self) {
  return self->d;
}

//  writes the data member QContactsPermissionPrivate *
//      QContactsPermission::U::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QContactsPermission1U1d(
    QContactsPermission::U *self,
    QContactsPermissionPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
