//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, instances of templates of the class: 5. Kept as it is when the
//  generator runs again.
//  Edited by hand on 2026-12-08 (Qt's public API alone):
//  ritual_cute_permission_value_ and the name of each permission class, for
//  QPermission.value, at the end of the file.
//  Edited by hand on 2026-12-22 (the ledger's P206): the constructor of a
//  QCalendarPermission, beside those of the other permission classes.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QPermission::QPermission()
extern "C" Q_DECL_EXPORT
QPermission *ritual_ZN11QPermissionC1Ev() {
  return new QPermission();
}

//  Qt::PermissionStatus QPermission::status() const
extern "C" Q_DECL_EXPORT
Qt::PermissionStatus ritual_ZNK11QPermission6statusEv(
    const QPermission *self) {
  return self->status();
}

//  QMetaType QPermission::type() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK11QPermission4typeEv(const QPermission *self) {
  return new QMetaType(self->type());
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QPermission &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK11QPermission(
    const QDebug *debug,
    const QPermission *a1) {
  return new QDebug(operator<<(*debug, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)


//  QPermission::~QPermission()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPermissionD1Ev(QPermission *self) {
  delete self;
}

//  QPermission::QPermission<QCameraPermission>(const QCameraPermission &t)
extern "C" Q_DECL_EXPORT
QPermission * ritual_ZN11QPermissionC1I17QCameraPermissionLb1EERKT_(
    const QCameraPermission *t) {
  return new QPermission(*t);
}

//  QPermission::QPermission<QMicrophonePermission>(const
//      QMicrophonePermission &t)
extern "C" Q_DECL_EXPORT
QPermission * ritual_ZN11QPermissionC1I21QMicrophonePermissionLb1EERKT_(
    const QMicrophonePermission *t) {
  return new QPermission(*t);
}

//  QPermission::QPermission<QLocationPermission>(const QLocationPermission
//      &t)
extern "C" Q_DECL_EXPORT
QPermission * ritual_ZN11QPermissionC1I19QLocationPermissionLb1EERKT_(
    const QLocationPermission *t) {
  return new QPermission(*t);
}

//  QPermission::QPermission<QBluetoothPermission>(const QBluetoothPermission
//      &t)
extern "C" Q_DECL_EXPORT
QPermission * ritual_ZN11QPermissionC1I20QBluetoothPermissionLb1EERKT_(
    const QBluetoothPermission *t) {
  return new QPermission(*t);
}

//  QPermission::QPermission<QCalendarPermission>(const QCalendarPermission
//      &t)
extern "C" Q_DECL_EXPORT
QPermission * ritual_ZN11QPermissionC1I19QCalendarPermissionLb1EERKT_(
    const QCalendarPermission *t) {
  return new QPermission(*t);
}

//  QPermission::QPermission<QContactsPermission>(const QContactsPermission
//      &t)
extern "C" Q_DECL_EXPORT
QPermission * ritual_ZN11QPermissionC1I19QContactsPermissionLb1EERKT_(
    const QContactsPermission *t) {
  return new QPermission(*t);
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qvariant.h>

//  QPermission::QPermission(const QPermission &other)
extern "C" Q_DECL_EXPORT
QPermission *ritual_ZN11QPermissionC1ERKS_(const QPermission *other) {
  return new QPermission(*other);
}





#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  the QMetaType of QPermission, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPermission() {
  return new QMetaType(QMetaType::fromType<QPermission>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

#if QT_CONFIG(permissions)
//  Added by hand on 2026-12-08 (Qt's public API alone), for
//  QPermission.value: Qt's public template 'std::optional<T>
//  QPermission::value<T>() const' for each permission class Qt declares,
//  as a new copy, or none where the permission is of another class.
#include <optional>

//  std::optional<QLocationPermission> QPermission::value<QLocationPermission>() const
extern "C" Q_DECL_EXPORT
QLocationPermission *ritual_cute_permission_value_QLocationPermission(
    const QPermission *self) {
  const std::optional<QLocationPermission> found = self->value<QLocationPermission>();
  return found ? new QLocationPermission(*found) : nullptr;
}

//  std::optional<QCalendarPermission> QPermission::value<QCalendarPermission>() const
extern "C" Q_DECL_EXPORT
QCalendarPermission *ritual_cute_permission_value_QCalendarPermission(
    const QPermission *self) {
  const std::optional<QCalendarPermission> found = self->value<QCalendarPermission>();
  return found ? new QCalendarPermission(*found) : nullptr;
}

//  std::optional<QContactsPermission> QPermission::value<QContactsPermission>() const
extern "C" Q_DECL_EXPORT
QContactsPermission *ritual_cute_permission_value_QContactsPermission(
    const QPermission *self) {
  const std::optional<QContactsPermission> found = self->value<QContactsPermission>();
  return found ? new QContactsPermission(*found) : nullptr;
}

//  std::optional<QBluetoothPermission> QPermission::value<QBluetoothPermission>() const
extern "C" Q_DECL_EXPORT
QBluetoothPermission *ritual_cute_permission_value_QBluetoothPermission(
    const QPermission *self) {
  const std::optional<QBluetoothPermission> found = self->value<QBluetoothPermission>();
  return found ? new QBluetoothPermission(*found) : nullptr;
}

//  std::optional<QCameraPermission> QPermission::value<QCameraPermission>() const
extern "C" Q_DECL_EXPORT
QCameraPermission *ritual_cute_permission_value_QCameraPermission(
    const QPermission *self) {
  const std::optional<QCameraPermission> found = self->value<QCameraPermission>();
  return found ? new QCameraPermission(*found) : nullptr;
}

//  std::optional<QMicrophonePermission> QPermission::value<QMicrophonePermission>() const
extern "C" Q_DECL_EXPORT
QMicrophonePermission *ritual_cute_permission_value_QMicrophonePermission(
    const QPermission *self) {
  const std::optional<QMicrophonePermission> found = self->value<QMicrophonePermission>();
  return found ? new QMicrophonePermission(*found) : nullptr;
}
#endif  // QT_CONFIG(permissions)
