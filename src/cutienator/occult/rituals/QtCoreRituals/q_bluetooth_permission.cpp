//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  void QBluetoothPermission::setCommunicationModes(CommunicationModes
//      modes)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBluetoothPermission21setCommunicationModesE6QFlagsINS_17CommunicationModeEE(
    QBluetoothPermission *self,
    int modes) {
  self->setCommunicationModes(
      QFlags<QBluetoothPermission::CommunicationMode>::fromInt(modes));
}

//  CommunicationModes QBluetoothPermission::communicationModes() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QBluetoothPermission18communicationModesEv(
    const QBluetoothPermission *self) {
  return static_cast<int>(self->communicationModes().toInt());
}

//  QBluetoothPermission::QBluetoothPermission()
extern "C" Q_DECL_EXPORT
QBluetoothPermission *ritual_ZN20QBluetoothPermissionC1Ev() {
  return new QBluetoothPermission();
}

//  QBluetoothPermission::QBluetoothPermission(const QBluetoothPermission
//      &other)
extern "C" Q_DECL_EXPORT
QBluetoothPermission *ritual_ZN20QBluetoothPermissionC1ERKS_(
    const QBluetoothPermission *other) {
  return new QBluetoothPermission(*other);
}

//  QBluetoothPermission::QBluetoothPermission(QBluetoothPermission &&other)
extern "C" Q_DECL_EXPORT
QBluetoothPermission *ritual_ZN20QBluetoothPermissionC1EOS_(
    QBluetoothPermission *other) {
  return new QBluetoothPermission(std::move(*other));
}

//  QBluetoothPermission::~QBluetoothPermission()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBluetoothPermissionD1Ev(QBluetoothPermission *self) {
  delete self;
}

//  QBluetoothPermission &QBluetoothPermission::operator=(const
//      QBluetoothPermission &other)
extern "C" Q_DECL_EXPORT
QBluetoothPermission *ritual_ZN20QBluetoothPermissionaSERKS_(
    QBluetoothPermission *self,
    const QBluetoothPermission *other) {
  return &(self->operator=(*other));
}

//  QBluetoothPermission
//      &QBluetoothPermission::operator=(QBluetoothPermission &&other)
extern "C" Q_DECL_EXPORT
QBluetoothPermission *ritual_ZN20QBluetoothPermissionaSEOS_(
    QBluetoothPermission *self,
    QBluetoothPermission *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QBluetoothPermission::swap(QBluetoothPermission &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBluetoothPermission4swapERS_(
    QBluetoothPermission *self,
    QBluetoothPermission *other) {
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

//  the QMetaType of QBluetoothPermission, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBluetoothPermission() {
  return new QMetaType(QMetaType::fromType<QBluetoothPermission>());
}

//  the meta-object moc wrote for QBluetoothPermission, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBluetoothPermission() {
  return &QBluetoothPermission::staticMetaObject;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
