//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qlowenergycharacteristic.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtBluetooth/qlowenergycharacteristic.h>
#include <QtCore/qstring.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qbytearray.h>
#include <QtBluetooth/qlowenergydescriptor.h>
#include <QtCore/qlist.h>
#include <QtCore/QSharedPointer>

//  QLowEnergyCharacteristic::QLowEnergyCharacteristic()
extern "C" Q_DECL_EXPORT
QLowEnergyCharacteristic *ritual_ZN24QLowEnergyCharacteristicC1Ev() {
  return new QLowEnergyCharacteristic();
}

//  QLowEnergyCharacteristic::QLowEnergyCharacteristic(const
//      QLowEnergyCharacteristic &other)
extern "C" Q_DECL_EXPORT
QLowEnergyCharacteristic *ritual_ZN24QLowEnergyCharacteristicC1ERKS_(
    const QLowEnergyCharacteristic *other) {
  return new QLowEnergyCharacteristic(*other);
}

//  QLowEnergyCharacteristic::~QLowEnergyCharacteristic()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QLowEnergyCharacteristicD1Ev(
    QLowEnergyCharacteristic *self) {
  delete self;
}

//  QLowEnergyCharacteristic &QLowEnergyCharacteristic::operator=(const
//      QLowEnergyCharacteristic &other)
extern "C" Q_DECL_EXPORT
QLowEnergyCharacteristic *ritual_ZN24QLowEnergyCharacteristicaSERKS_(
    QLowEnergyCharacteristic *self,
    const QLowEnergyCharacteristic *other) {
  return &(self->operator=(*other));
}

//  bool operator==(const QLowEnergyCharacteristic &a, const
//      QLowEnergyCharacteristic &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK24QLowEnergyCharacteristicS1_(
    const QLowEnergyCharacteristic *a,
    const QLowEnergyCharacteristic *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QLowEnergyCharacteristic &a, const
//      QLowEnergyCharacteristic &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK24QLowEnergyCharacteristicS1_(
    const QLowEnergyCharacteristic *a,
    const QLowEnergyCharacteristic *b) {
  return operator!=(*a, *b);
}

//  QString QLowEnergyCharacteristic::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QLowEnergyCharacteristic4nameEv(
    const QLowEnergyCharacteristic *self) {
  return new QString(self->name());
}

//  QBluetoothUuid QLowEnergyCharacteristic::uuid() const
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZNK24QLowEnergyCharacteristic4uuidEv(
    const QLowEnergyCharacteristic *self) {
  return new QBluetoothUuid(self->uuid());
}

//  QByteArray QLowEnergyCharacteristic::value() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK24QLowEnergyCharacteristic5valueEv(
    const QLowEnergyCharacteristic *self) {
  return new QByteArray(self->value());
}

//  QLowEnergyCharacteristic::PropertyTypes
//      QLowEnergyCharacteristic::properties() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QLowEnergyCharacteristic10propertiesEv(
    const QLowEnergyCharacteristic *self) {
  return static_cast<int>(self->properties().toInt());
}

//  QLowEnergyDescriptor QLowEnergyCharacteristic::descriptor(const
//      QBluetoothUuid &uuid) const
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptor *ritual_ZNK24QLowEnergyCharacteristic10descriptorERK14QBluetoothUuid(
    const QLowEnergyCharacteristic *self,
    const QBluetoothUuid *uuid) {
  return new QLowEnergyDescriptor(self->descriptor(*uuid));
}

//  QList<QLowEnergyDescriptor> QLowEnergyCharacteristic::descriptors() const
extern "C" Q_DECL_EXPORT
QList<QLowEnergyDescriptor> *ritual_ZNK24QLowEnergyCharacteristic11descriptorsEv(
    const QLowEnergyCharacteristic *self) {
  return new QList<QLowEnergyDescriptor>(self->descriptors());
}

//  QLowEnergyDescriptor
//      QLowEnergyCharacteristic::clientCharacteristicConfiguration() const
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptor *ritual_ZNK24QLowEnergyCharacteristic33clientCharacteristicConfigurationEv(
    const QLowEnergyCharacteristic *self) {
  return new QLowEnergyDescriptor(self->clientCharacteristicConfiguration());
}

//  bool QLowEnergyCharacteristic::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QLowEnergyCharacteristic7isValidEv(
    const QLowEnergyCharacteristic *self) {
  return self->isValid();
}

//  QLowEnergyHandle QLowEnergyCharacteristic::handle() const
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_ZNK24QLowEnergyCharacteristic6handleEv(
    const QLowEnergyCharacteristic *self) {
  return self->handle();
}

//  QLowEnergyHandle QLowEnergyCharacteristic::attributeHandle() const
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_ZNK24QLowEnergyCharacteristic15attributeHandleEv(
    const QLowEnergyCharacteristic *self) {
  return self->attributeHandle();
}

//  QLowEnergyCharacteristic::QLowEnergyCharacteristic(QSharedPointer<QLowEne
//      rgyServicePrivate> p, QLowEnergyHandle handle)
extern "C" Q_DECL_EXPORT
QLowEnergyCharacteristic *ritual_ZN24QLowEnergyCharacteristicC1E14QSharedPointerI24QLowEnergyServicePrivateEt(
    const QSharedPointer<QLowEnergyServicePrivate> *p,
    QLowEnergyHandle handle) {
  return new QLowEnergyCharacteristic(*p, handle);
}

//  bool QLowEnergyCharacteristic::equals(const QLowEnergyCharacteristic &a,
//      const QLowEnergyCharacteristic &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QLowEnergyCharacteristic6equalsERKS_S1_(
    const QLowEnergyCharacteristic *a,
    const QLowEnergyCharacteristic *b) {
  return QLowEnergyCharacteristic::equals(*a, *b);
}

//  QList<QLowEnergyCharacteristic>::QList()
extern "C" Q_DECL_EXPORT
QList<QLowEnergyCharacteristic> *ritual_list_make_QLowEnergyCharacteristic() {
  return new QList<QLowEnergyCharacteristic>();
}

//  void QList<QLowEnergyCharacteristic>::append(const
//      QLowEnergyCharacteristic &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLowEnergyCharacteristic(
    QList<QLowEnergyCharacteristic> *self,
    const QLowEnergyCharacteristic *element) {
  self->append(*element);
}

//  qsizetype QList<QLowEnergyCharacteristic>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLowEnergyCharacteristic(
    const QList<QLowEnergyCharacteristic> *self) {
  return self->size();
}

//  const QLowEnergyCharacteristic
//      &QList<QLowEnergyCharacteristic>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLowEnergyCharacteristic *ritual_list_at_QLowEnergyCharacteristic(
    const QList<QLowEnergyCharacteristic> *self,
    long long index) {
  return new QLowEnergyCharacteristic(self->at(index));
}

//  QList<QLowEnergyCharacteristic>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLowEnergyCharacteristic(
    QList<QLowEnergyCharacteristic> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLowEnergyCharacteristicPrivate *
//      QLowEnergyCharacteristic::data
extern "C" Q_DECL_EXPORT
QLowEnergyCharacteristicPrivate *ritual_get_24QLowEnergyCharacteristic4data(
    QLowEnergyCharacteristic *self) {
  return self->data;
}

//  writes the data member QLowEnergyCharacteristicPrivate *
//      QLowEnergyCharacteristic::data
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyCharacteristic4data(
    QLowEnergyCharacteristic *self,
    QLowEnergyCharacteristicPrivate *value) {
  self->data = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtBluetooth/QtBluetooth>
#include <QtBluetooth/private/qlowenergyserviceprivate_p.h>

//  reads the data member QSharedPointer<QLowEnergyServicePrivate>
//      QLowEnergyCharacteristic::d_ptr
extern "C" Q_DECL_EXPORT
QSharedPointer<QLowEnergyServicePrivate> *ritual_get_24QLowEnergyCharacteristic5d_ptr(
    QLowEnergyCharacteristic *self) {
  return new QSharedPointer<QLowEnergyServicePrivate>(self->d_ptr);
}

//  writes the data member QSharedPointer<QLowEnergyServicePrivate>
//      QLowEnergyCharacteristic::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_24QLowEnergyCharacteristic5d_ptr(
    QLowEnergyCharacteristic *self,
    const QSharedPointer<QLowEnergyServicePrivate> *value) {
  self->d_ptr = value ? *value : QSharedPointer<QLowEnergyServicePrivate>();
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (get)
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate *ritual_get_QLowEnergyCharacteristic__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  return self->get();
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QLowEnergyServicePrivate> *ritual_share_QLowEnergyCharacteristic__qsp_QLowEnergyServicePrivate(
    QLowEnergyServicePrivate *self) {
  return new QSharedPointer<QLowEnergyServicePrivate>(self);
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QLowEnergyCharacteristic__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLowEnergyCharacteristic, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyCharacteristic() {
  return new QMetaType(QMetaType::fromType<QLowEnergyCharacteristic>());
}

//  the QMetaType of QList<QLowEnergyCharacteristic>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLowEnergyCharacteristic() {
  return new QMetaType(QMetaType::fromType<QList<QLowEnergyCharacteristic>>());
}

//  the QMetaSequence of QList<QLowEnergyCharacteristic>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLowEnergyCharacteristic() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLowEnergyCharacteristic>>());
}
