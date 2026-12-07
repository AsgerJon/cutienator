//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>
#include <QtCore/QLocationPermission>

//  QLocationPermission::U::U()
extern "C" Q_DECL_EXPORT
QLocationPermission::U *ritual_ZN19QLocationPermission1UC1Ev() {
  return new QLocationPermission::U();
}

//  QLocationPermission::U::U(ShortData _data)
extern "C" Q_DECL_EXPORT
QLocationPermission::U *ritual_ZN19QLocationPermission1UC1ENS_9ShortDataE(
    const QLocationPermission::ShortData *_data) {
  return new QLocationPermission::U(*_data);
}

//  QLocationPermission::U::U(QLocationPermissionPrivate *_d)
extern "C" Q_DECL_EXPORT
QLocationPermission::U *ritual_ZN19QLocationPermission1UC1EP26QLocationPermissionPrivate(
    QLocationPermissionPrivate *_d) {
  return new QLocationPermission::U(_d);
}

//  reads the data member QLocationPermissionPrivate *
//      QLocationPermission::U::d
extern "C" Q_DECL_EXPORT
QLocationPermissionPrivate *ritual_get_19QLocationPermission1U1d(
    QLocationPermission::U *self) {
  return self->d;
}

//  writes the data member QLocationPermissionPrivate *
//      QLocationPermission::U::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocationPermission1U1d(
    QLocationPermission::U *self,
    QLocationPermissionPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QLocationPermission::U::~U()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QLocationPermission1UD1Ev(QLocationPermission::U *self) {
  delete self;
}

//  reads the data member ShortData QLocationPermission::U::data
extern "C" Q_DECL_EXPORT
QLocationPermission::ShortData *ritual_get_19QLocationPermission1U4data(
    QLocationPermission::U *self) {
  return &self->data;
}

//  writes the data member ShortData QLocationPermission::U::data
extern "C" Q_DECL_EXPORT
void ritual_set_19QLocationPermission1U4data(
    QLocationPermission::U *self,
    const QLocationPermission::ShortData *value) {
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

//  the QMetaType of QLocationPermission::U, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocationPermission_U() {
  return new QMetaType(QMetaType::fromType<QLocationPermission::U>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
