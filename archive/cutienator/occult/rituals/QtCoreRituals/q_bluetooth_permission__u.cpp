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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QBluetoothPermission::U::~U()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBluetoothPermission1UD1Ev(QBluetoothPermission::U *self) {
  delete self;
}

//  reads the data member ShortData QBluetoothPermission::U::data
extern "C" Q_DECL_EXPORT
QBluetoothPermission::ShortData *ritual_get_20QBluetoothPermission1U4data(
    QBluetoothPermission::U *self) {
  return &self->data;
}

//  writes the data member ShortData QBluetoothPermission::U::data
extern "C" Q_DECL_EXPORT
void ritual_set_20QBluetoothPermission1U4data(
    QBluetoothPermission::U *self,
    const QBluetoothPermission::ShortData *value) {
  self->data = *value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  the QMetaType of QBluetoothPermission::U, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBluetoothPermission_U() {
  return new QMetaType(QMetaType::fromType<QBluetoothPermission::U>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
