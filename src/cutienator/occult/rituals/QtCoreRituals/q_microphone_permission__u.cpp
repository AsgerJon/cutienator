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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QMicrophonePermission::U::~U()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMicrophonePermission1UD1Ev(QMicrophonePermission::U *self) {
  delete self;
}

//  reads the data member ShortData QMicrophonePermission::U::data
extern "C" Q_DECL_EXPORT
QMicrophonePermission::ShortData *ritual_get_21QMicrophonePermission1U4data(
    QMicrophonePermission::U *self) {
  return &self->data;
}

//  writes the data member ShortData QMicrophonePermission::U::data
extern "C" Q_DECL_EXPORT
void ritual_set_21QMicrophonePermission1U4data(
    QMicrophonePermission::U *self,
    const QMicrophonePermission::ShortData *value) {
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

//  the QMetaType of QMicrophonePermission::U, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMicrophonePermission_U() {
  return new QMetaType(QMetaType::fromType<QMicrophonePermission::U>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
