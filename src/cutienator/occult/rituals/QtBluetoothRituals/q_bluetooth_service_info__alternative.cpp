//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qbluetoothserviceinfo.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtBluetooth/qbluetoothserviceinfo.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QBluetoothServiceInfo::Alternative::Alternative()
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo::Alternative *ritual_ZN21QBluetoothServiceInfo11AlternativeC1Ev() {
  return new QBluetoothServiceInfo::Alternative();
}

//  QBluetoothServiceInfo::Alternative::Alternative(const QList<QVariant>
//      &list)
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo::Alternative *ritual_ZN21QBluetoothServiceInfo11AlternativeC1ERK5QListI8QVariantE(
    const QList<QVariant> *list) {
  return new QBluetoothServiceInfo::Alternative(*list);
}

//  QBluetoothServiceInfo::Alternative::~Alternative()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBluetoothServiceInfo11AlternativeD1Ev(
    QBluetoothServiceInfo::Alternative *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBluetoothServiceInfo::Alternative::Alternative(const
//      QBluetoothServiceInfo::Alternative &other)
extern "C" Q_DECL_EXPORT
QBluetoothServiceInfo::Alternative *ritual_ZN21QBluetoothServiceInfo11AlternativeC1ERKS0_(
    const QBluetoothServiceInfo::Alternative *other) {
  return new QBluetoothServiceInfo::Alternative(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBluetoothServiceInfo::Alternative, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBluetoothServiceInfo_Alternative() {
  return new QMetaType(QMetaType::fromType<QBluetoothServiceInfo::Alternative>());
}
