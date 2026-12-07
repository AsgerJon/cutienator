//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)
#include <QtCore/qpermissions.h>

//  QBluetoothPermission::ShortData::ShortData()
extern "C" Q_DECL_EXPORT
QBluetoothPermission::ShortData *ritual_ZN20QBluetoothPermission9ShortDataC1Ev() {
  return new QBluetoothPermission::ShortData();
}

//  reads the data member CommunicationMode
//      QBluetoothPermission::ShortData::mode
extern "C" Q_DECL_EXPORT
QBluetoothPermission::CommunicationMode ritual_get_20QBluetoothPermission9ShortData4mode(
    QBluetoothPermission::ShortData *self) {
  return self->mode;
}

//  writes the data member CommunicationMode
//      QBluetoothPermission::ShortData::mode
extern "C" Q_DECL_EXPORT
void ritual_set_20QBluetoothPermission9ShortData4mode(
    QBluetoothPermission::ShortData *self,
    QBluetoothPermission::CommunicationMode value) {
  self->mode = value;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  QBluetoothPermission::ShortData::~ShortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QBluetoothPermission9ShortDataD1Ev(
    QBluetoothPermission::ShortData *self) {
  delete self;
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(permissions)
#if QT_CONFIG(permissions)

//  the QMetaType of QBluetoothPermission::ShortData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBluetoothPermission_ShortData() {
  return new QMetaType(QMetaType::fromType<QBluetoothPermission::ShortData>());
}

#endif  // QT_CONFIG(permissions)
#endif  // QT_CONFIG(permissions)
