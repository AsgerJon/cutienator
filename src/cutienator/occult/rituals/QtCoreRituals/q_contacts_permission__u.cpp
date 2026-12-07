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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QContactsPermission::U::~U()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QContactsPermission1UD1Ev(QContactsPermission::U *self) {
  delete self;
}

//  reads the data member ShortData QContactsPermission::U::data
extern "C" Q_DECL_EXPORT
QContactsPermission::ShortData *ritual_get_19QContactsPermission1U4data(
    QContactsPermission::U *self) {
  return &self->data;
}

//  writes the data member ShortData QContactsPermission::U::data
extern "C" Q_DECL_EXPORT
void ritual_set_19QContactsPermission1U4data(
    QContactsPermission::U *self,
    const QContactsPermission::ShortData *value) {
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

//  the QMetaType of QContactsPermission::U, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QContactsPermission_U() {
  return new QMetaType(QMetaType::fromType<QContactsPermission::U>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
