//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  void QCalendarPermission::setAccessMode(AccessMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCalendarPermission13setAccessModeENS_10AccessModeE(
    QCalendarPermission *self,
    QCalendarPermission::AccessMode mode) {
  self->setAccessMode(mode);
}

//  AccessMode QCalendarPermission::accessMode() const
extern "C" Q_DECL_EXPORT
QCalendarPermission::AccessMode ritual_ZNK19QCalendarPermission10accessModeEv(
    const QCalendarPermission *self) {
  return self->accessMode();
}

//  QCalendarPermission::QCalendarPermission()
extern "C" Q_DECL_EXPORT
QCalendarPermission *ritual_ZN19QCalendarPermissionC1Ev() {
  return new QCalendarPermission();
}

//  QCalendarPermission::QCalendarPermission(const QCalendarPermission
//      &other)
extern "C" Q_DECL_EXPORT
QCalendarPermission *ritual_ZN19QCalendarPermissionC1ERKS_(
    const QCalendarPermission *other) {
  return new QCalendarPermission(*other);
}

//  QCalendarPermission::QCalendarPermission(QCalendarPermission &&other)
extern "C" Q_DECL_EXPORT
QCalendarPermission *ritual_ZN19QCalendarPermissionC1EOS_(
    QCalendarPermission *other) {
  return new QCalendarPermission(std::move(*other));
}

//  QCalendarPermission::~QCalendarPermission()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCalendarPermissionD1Ev(QCalendarPermission *self) {
  delete self;
}

//  QCalendarPermission &QCalendarPermission::operator=(const
//      QCalendarPermission &other)
extern "C" Q_DECL_EXPORT
QCalendarPermission *ritual_ZN19QCalendarPermissionaSERKS_(
    QCalendarPermission *self,
    const QCalendarPermission *other) {
  return &(self->operator=(*other));
}

//  QCalendarPermission &QCalendarPermission::operator=(QCalendarPermission
//      &&other)
extern "C" Q_DECL_EXPORT
QCalendarPermission *ritual_ZN19QCalendarPermissionaSEOS_(
    QCalendarPermission *self,
    QCalendarPermission *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QCalendarPermission::swap(QCalendarPermission &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCalendarPermission4swapERS_(
    QCalendarPermission *self,
    QCalendarPermission *other) {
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

//  the QMetaType of QCalendarPermission, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCalendarPermission() {
  return new QMetaType(QMetaType::fromType<QCalendarPermission>());
}

//  the meta-object moc wrote for QCalendarPermission, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCalendarPermission() {
  return &QCalendarPermission::staticMetaObject;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
