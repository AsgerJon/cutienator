//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qlowenergyadvertisingparameters.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtBluetooth/qlowenergyadvertisingparameters.h>
#include <QtBluetooth/qbluetoothaddress.h>

//  QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo(const
//      QBluetoothAddress &addr, QLowEnergyController::RemoteAddressType t)
extern "C" Q_DECL_EXPORT
QLowEnergyAdvertisingParameters::AddressInfo *ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoC1ERK17QBluetoothAddressN20QLowEnergyController17RemoteAddressTypeE(
    const QBluetoothAddress *addr,
    QLowEnergyController::RemoteAddressType t) {
  return new QLowEnergyAdvertisingParameters::AddressInfo(*addr, t);
}

//  QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo()
extern "C" Q_DECL_EXPORT
QLowEnergyAdvertisingParameters::AddressInfo *ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoC1Ev() {
  return new QLowEnergyAdvertisingParameters::AddressInfo();
}

//  bool operator==(const AddressInfo &a, const AddressInfo &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN31QLowEnergyAdvertisingParameters11AddressInfoES2_(
    const QLowEnergyAdvertisingParameters::AddressInfo *a,
    const QLowEnergyAdvertisingParameters::AddressInfo *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const AddressInfo &a, const AddressInfo &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN31QLowEnergyAdvertisingParameters11AddressInfoES2_(
    const QLowEnergyAdvertisingParameters::AddressInfo *a,
    const QLowEnergyAdvertisingParameters::AddressInfo *b) {
  return operator!=(*a, *b);
}

//  bool QLowEnergyAdvertisingParameters::AddressInfo::equals(const
//      AddressInfo &a, const AddressInfo &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfo6equalsERKS0_S2_(
    const QLowEnergyAdvertisingParameters::AddressInfo *a,
    const QLowEnergyAdvertisingParameters::AddressInfo *b) {
  return QLowEnergyAdvertisingParameters::AddressInfo::equals(*a, *b);
}

//  QLowEnergyAdvertisingParameters::AddressInfo::~AddressInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoD1Ev(
    QLowEnergyAdvertisingParameters::AddressInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QLowEnergyAdvertisingParameters::AddressInfo::AddressInfo(const
//      QLowEnergyAdvertisingParameters::AddressInfo &other)
extern "C" Q_DECL_EXPORT
QLowEnergyAdvertisingParameters::AddressInfo *ritual_ZN31QLowEnergyAdvertisingParameters11AddressInfoC1ERKS0_(
    const QLowEnergyAdvertisingParameters::AddressInfo *other) {
  return new QLowEnergyAdvertisingParameters::AddressInfo(*other);
}

//  reads the data member QBluetoothAddress
//      QLowEnergyAdvertisingParameters::AddressInfo::address
extern "C" Q_DECL_EXPORT
QBluetoothAddress *ritual_get_31QLowEnergyAdvertisingParameters11AddressInfo7address(
    QLowEnergyAdvertisingParameters::AddressInfo *self) {
  return &self->address;
}

//  writes the data member QBluetoothAddress
//      QLowEnergyAdvertisingParameters::AddressInfo::address
extern "C" Q_DECL_EXPORT
void ritual_set_31QLowEnergyAdvertisingParameters11AddressInfo7address(
    QLowEnergyAdvertisingParameters::AddressInfo *self,
    const QBluetoothAddress *value) {
  self->address = *value;
}

//  reads the data member QLowEnergyController::RemoteAddressType
//      QLowEnergyAdvertisingParameters::AddressInfo::type
extern "C" Q_DECL_EXPORT
QLowEnergyController::RemoteAddressType ritual_get_31QLowEnergyAdvertisingParameters11AddressInfo4type(
    QLowEnergyAdvertisingParameters::AddressInfo *self) {
  return self->type;
}

//  writes the data member QLowEnergyController::RemoteAddressType
//      QLowEnergyAdvertisingParameters::AddressInfo::type
extern "C" Q_DECL_EXPORT
void ritual_set_31QLowEnergyAdvertisingParameters11AddressInfo4type(
    QLowEnergyAdvertisingParameters::AddressInfo *self,
    QLowEnergyController::RemoteAddressType value) {
  self->type = value;
}

//  QList<QLowEnergyAdvertisingParameters::AddressInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QLowEnergyAdvertisingParameters::AddressInfo> *ritual_list_make_QLowEnergyAdvertisingParameters__AddressInfo() {
  return new QList<QLowEnergyAdvertisingParameters::AddressInfo>();
}

//  void QList<QLowEnergyAdvertisingParameters::AddressInfo>::append(const
//      QLowEnergyAdvertisingParameters::AddressInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLowEnergyAdvertisingParameters__AddressInfo(
    QList<QLowEnergyAdvertisingParameters::AddressInfo> *self,
    const QLowEnergyAdvertisingParameters::AddressInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QLowEnergyAdvertisingParameters::AddressInfo>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLowEnergyAdvertisingParameters__AddressInfo(
    const QList<QLowEnergyAdvertisingParameters::AddressInfo> *self) {
  return self->size();
}

//  const QLowEnergyAdvertisingParameters::AddressInfo
//      &QList<QLowEnergyAdvertisingParameters::AddressInfo>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QLowEnergyAdvertisingParameters::AddressInfo *ritual_list_at_QLowEnergyAdvertisingParameters__AddressInfo(
    const QList<QLowEnergyAdvertisingParameters::AddressInfo> *self,
    long long index) {
  return new QLowEnergyAdvertisingParameters::AddressInfo(self->at(index));
}

//  QList<QLowEnergyAdvertisingParameters::AddressInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLowEnergyAdvertisingParameters__AddressInfo(
    QList<QLowEnergyAdvertisingParameters::AddressInfo> *self) {
  delete self;
}
