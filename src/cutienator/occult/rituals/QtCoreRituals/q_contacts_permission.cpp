//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  void QContactsPermission::setAccessMode(AccessMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QContactsPermission13setAccessModeENS_10AccessModeE(
    QContactsPermission *self,
    QContactsPermission::AccessMode mode) {
  self->setAccessMode(mode);
}

//  AccessMode QContactsPermission::accessMode() const
extern "C" Q_DECL_EXPORT
QContactsPermission::AccessMode ritual_ZNK19QContactsPermission10accessModeEv(
    const QContactsPermission *self) {
  return self->accessMode();
}

//  QContactsPermission::QContactsPermission()
extern "C" Q_DECL_EXPORT
QContactsPermission *ritual_ZN19QContactsPermissionC1Ev() {
  return new QContactsPermission();
}

//  QContactsPermission::QContactsPermission(const QContactsPermission
//      &other)
extern "C" Q_DECL_EXPORT
QContactsPermission *ritual_ZN19QContactsPermissionC1ERKS_(
    const QContactsPermission *other) {
  return new QContactsPermission(*other);
}

//  QContactsPermission::QContactsPermission(QContactsPermission &&other)
extern "C" Q_DECL_EXPORT
QContactsPermission *ritual_ZN19QContactsPermissionC1EOS_(
    QContactsPermission *other) {
  return new QContactsPermission(std::move(*other));
}

//  QContactsPermission::~QContactsPermission()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QContactsPermissionD1Ev(QContactsPermission *self) {
  delete self;
}

//  QContactsPermission &QContactsPermission::operator=(const
//      QContactsPermission &other)
extern "C" Q_DECL_EXPORT
QContactsPermission *ritual_ZN19QContactsPermissionaSERKS_(
    QContactsPermission *self,
    const QContactsPermission *other) {
  return &(self->operator=(*other));
}

//  QContactsPermission &QContactsPermission::operator=(QContactsPermission
//      &&other)
extern "C" Q_DECL_EXPORT
QContactsPermission *ritual_ZN19QContactsPermissionaSEOS_(
    QContactsPermission *self,
    QContactsPermission *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QContactsPermission::swap(QContactsPermission &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QContactsPermission4swapERS_(
    QContactsPermission *self,
    QContactsPermission *other) {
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

//  the QMetaType of QContactsPermission, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QContactsPermission() {
  return new QMetaType(QMetaType::fromType<QContactsPermission>());
}

//  the meta-object moc wrote for QContactsPermission, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QContactsPermission() {
  return &QContactsPermission::staticMetaObject;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
