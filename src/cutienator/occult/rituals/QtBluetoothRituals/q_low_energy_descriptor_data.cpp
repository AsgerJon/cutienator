//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qlowenergydescriptordata.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtBluetooth/qlowenergydescriptordata.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QLowEnergyDescriptorData::QLowEnergyDescriptorData()
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptorData *ritual_ZN24QLowEnergyDescriptorDataC1Ev() {
  return new QLowEnergyDescriptorData();
}

//  QLowEnergyDescriptorData::QLowEnergyDescriptorData(const QBluetoothUuid
//      &uuid, const QByteArray &value)
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptorData *ritual_ZN24QLowEnergyDescriptorDataC1ERK14QBluetoothUuidRK10QByteArray(
    const QBluetoothUuid *uuid,
    const QByteArray *value) {
  return new QLowEnergyDescriptorData(*uuid, *value);
}

//  QLowEnergyDescriptorData::QLowEnergyDescriptorData(const
//      QLowEnergyDescriptorData &other)
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptorData *ritual_ZN24QLowEnergyDescriptorDataC1ERKS_(
    const QLowEnergyDescriptorData *other) {
  return new QLowEnergyDescriptorData(*other);
}

//  QLowEnergyDescriptorData::~QLowEnergyDescriptorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyDescriptorDataD1Ev(
    QLowEnergyDescriptorData *self) {
  delete self;
}

//  QLowEnergyDescriptorData &QLowEnergyDescriptorData::operator=(const
//      QLowEnergyDescriptorData &other)
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptorData *ritual_ZN24QLowEnergyDescriptorDataaSERKS_(
    QLowEnergyDescriptorData *self,
    const QLowEnergyDescriptorData *other) {
  return &(self->operator=(*other));
}

//  bool operator==(const QLowEnergyDescriptorData &a, const
//      QLowEnergyDescriptorData &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK24QLowEnergyDescriptorDataS1_(
    const QLowEnergyDescriptorData *a,
    const QLowEnergyDescriptorData *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QLowEnergyDescriptorData &a, const
//      QLowEnergyDescriptorData &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK24QLowEnergyDescriptorDataS1_(
    const QLowEnergyDescriptorData *a,
    const QLowEnergyDescriptorData *b) {
  return operator!=(*a, *b);
}

//  QByteArray QLowEnergyDescriptorData::value() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK24QLowEnergyDescriptorData5valueEv(
    const QLowEnergyDescriptorData *self) {
  return new QByteArray(self->value());
}

//  void QLowEnergyDescriptorData::setValue(const QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyDescriptorData8setValueERK10QByteArray(
    QLowEnergyDescriptorData *self,
    const QByteArray *value) {
  self->setValue(*value);
}

//  QBluetoothUuid QLowEnergyDescriptorData::uuid() const
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZNK24QLowEnergyDescriptorData4uuidEv(
    const QLowEnergyDescriptorData *self) {
  return new QBluetoothUuid(self->uuid());
}

//  void QLowEnergyDescriptorData::setUuid(const QBluetoothUuid &uuid)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyDescriptorData7setUuidERK14QBluetoothUuid(
    QLowEnergyDescriptorData *self,
    const QBluetoothUuid *uuid) {
  self->setUuid(*uuid);
}

//  bool QLowEnergyDescriptorData::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QLowEnergyDescriptorData7isValidEv(
    const QLowEnergyDescriptorData *self) {
  return self->isValid();
}

//  void QLowEnergyDescriptorData::setReadPermissions(bool readable,
//      QBluetooth::AttAccessConstraints constraints)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyDescriptorData18setReadPermissionsEb6QFlagsIN10QBluetooth19AttAccessConstraintEE(
    QLowEnergyDescriptorData *self,
    bool readable,
    int constraints) {
  self->setReadPermissions(
      readable,
      QFlags<QBluetooth::AttAccessConstraint>::fromInt(constraints));
}

//  bool QLowEnergyDescriptorData::isReadable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QLowEnergyDescriptorData10isReadableEv(
    const QLowEnergyDescriptorData *self) {
  return self->isReadable();
}

//  QBluetooth::AttAccessConstraints
//      QLowEnergyDescriptorData::readConstraints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QLowEnergyDescriptorData15readConstraintsEv(
    const QLowEnergyDescriptorData *self) {
  return static_cast<int>(self->readConstraints().toInt());
}

//  void QLowEnergyDescriptorData::setWritePermissions(bool writable,
//      QBluetooth::AttAccessConstraints constraints)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyDescriptorData19setWritePermissionsEb6QFlagsIN10QBluetooth19AttAccessConstraintEE(
    QLowEnergyDescriptorData *self,
    bool writable,
    int constraints) {
  self->setWritePermissions(
      writable,
      QFlags<QBluetooth::AttAccessConstraint>::fromInt(constraints));
}

//  bool QLowEnergyDescriptorData::isWritable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QLowEnergyDescriptorData10isWritableEv(
    const QLowEnergyDescriptorData *self) {
  return self->isWritable();
}

//  QBluetooth::AttAccessConstraints
//      QLowEnergyDescriptorData::writeConstraints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QLowEnergyDescriptorData16writeConstraintsEv(
    const QLowEnergyDescriptorData *self) {
  return static_cast<int>(self->writeConstraints().toInt());
}

//  void QLowEnergyDescriptorData::swap(QLowEnergyDescriptorData &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyDescriptorData4swapERS_(
    QLowEnergyDescriptorData *self,
    QLowEnergyDescriptorData *other) {
  self->swap(*other);
}

//  bool QLowEnergyDescriptorData::equals(const QLowEnergyDescriptorData &a,
//      const QLowEnergyDescriptorData &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QLowEnergyDescriptorData6equalsERKS_S1_(
    const QLowEnergyDescriptorData *a,
    const QLowEnergyDescriptorData *b) {
  return QLowEnergyDescriptorData::equals(*a, *b);
}

//  QList<QLowEnergyDescriptorData>::QList()
extern "C" Q_DECL_EXPORT
QList<QLowEnergyDescriptorData> *ritual_list_make_QLowEnergyDescriptorData() {
  return new QList<QLowEnergyDescriptorData>();
}

//  void QList<QLowEnergyDescriptorData>::append(const
//      QLowEnergyDescriptorData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLowEnergyDescriptorData(
    QList<QLowEnergyDescriptorData> *self,
    const QLowEnergyDescriptorData *element) {
  self->append(*element);
}

//  qsizetype QList<QLowEnergyDescriptorData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLowEnergyDescriptorData(
    const QList<QLowEnergyDescriptorData> *self) {
  return self->size();
}

//  const QLowEnergyDescriptorData
//      &QList<QLowEnergyDescriptorData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptorData *ritual_list_at_QLowEnergyDescriptorData(
    const QList<QLowEnergyDescriptorData> *self,
    long long index) {
  return new QLowEnergyDescriptorData(self->at(index));
}

//  QList<QLowEnergyDescriptorData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLowEnergyDescriptorData(
    QList<QLowEnergyDescriptorData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLowEnergyDescriptorData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyDescriptorData() {
  return new QMetaType(QMetaType::fromType<QLowEnergyDescriptorData>());
}

//  the QMetaType of QList<QLowEnergyDescriptorData>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLowEnergyDescriptorData() {
  return new QMetaType(QMetaType::fromType<QList<QLowEnergyDescriptorData>>());
}

//  the QMetaSequence of QList<QLowEnergyDescriptorData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLowEnergyDescriptorData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLowEnergyDescriptorData>>());
}
