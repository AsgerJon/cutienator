//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QMicrophonePermission::QMicrophonePermission()
extern "C" Q_DECL_EXPORT
QMicrophonePermission *ritual_ZN21QMicrophonePermissionC1Ev() {
  return new QMicrophonePermission();
}

//  QMicrophonePermission::QMicrophonePermission(const QMicrophonePermission
//      &other)
extern "C" Q_DECL_EXPORT
QMicrophonePermission *ritual_ZN21QMicrophonePermissionC1ERKS_(
    const QMicrophonePermission *other) {
  return new QMicrophonePermission(*other);
}

//  QMicrophonePermission::QMicrophonePermission(QMicrophonePermission
//      &&other)
extern "C" Q_DECL_EXPORT
QMicrophonePermission *ritual_ZN21QMicrophonePermissionC1EOS_(
    QMicrophonePermission *other) {
  return new QMicrophonePermission(std::move(*other));
}

//  QMicrophonePermission::~QMicrophonePermission()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMicrophonePermissionD1Ev(QMicrophonePermission *self) {
  delete self;
}

//  QMicrophonePermission &QMicrophonePermission::operator=(const
//      QMicrophonePermission &other)
extern "C" Q_DECL_EXPORT
QMicrophonePermission *ritual_ZN21QMicrophonePermissionaSERKS_(
    QMicrophonePermission *self,
    const QMicrophonePermission *other) {
  return &(self->operator=(*other));
}

//  QMicrophonePermission
//      &QMicrophonePermission::operator=(QMicrophonePermission &&other)
extern "C" Q_DECL_EXPORT
QMicrophonePermission *ritual_ZN21QMicrophonePermissionaSEOS_(
    QMicrophonePermission *self,
    QMicrophonePermission *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QMicrophonePermission::swap(QMicrophonePermission &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMicrophonePermission4swapERS_(
    QMicrophonePermission *self,
    QMicrophonePermission *other) {
  self->swap(*other);
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  the QMetaType of QMicrophonePermission, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMicrophonePermission() {
  return new QMetaType(QMetaType::fromType<QMicrophonePermission>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
