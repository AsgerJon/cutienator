//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/qlowenergydescriptor.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtBluetooth/qlowenergydescriptor.h>
#include <QtCore/qbytearray.h>
#include <QtBluetooth/qbluetoothuuid.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/QSharedPointer>

//  QLowEnergyDescriptor::QLowEnergyDescriptor()
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptor *ritual_ZN20QLowEnergyDescriptorC1Ev() {
  return new QLowEnergyDescriptor();
}

//  QLowEnergyDescriptor::QLowEnergyDescriptor(const QLowEnergyDescriptor
//      &other)
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptor *ritual_ZN20QLowEnergyDescriptorC1ERKS_(
    const QLowEnergyDescriptor *other) {
  return new QLowEnergyDescriptor(*other);
}

//  QLowEnergyDescriptor::~QLowEnergyDescriptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLowEnergyDescriptorD1Ev(QLowEnergyDescriptor *self) {
  delete self;
}

//  QLowEnergyDescriptor &QLowEnergyDescriptor::operator=(const
//      QLowEnergyDescriptor &other)
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptor *ritual_ZN20QLowEnergyDescriptoraSERKS_(
    QLowEnergyDescriptor *self,
    const QLowEnergyDescriptor *other) {
  return &(self->operator=(*other));
}

//  bool operator==(const QLowEnergyDescriptor &a, const QLowEnergyDescriptor
//      &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK20QLowEnergyDescriptorS1_(
    const QLowEnergyDescriptor *a,
    const QLowEnergyDescriptor *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QLowEnergyDescriptor &a, const QLowEnergyDescriptor
//      &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK20QLowEnergyDescriptorS1_(
    const QLowEnergyDescriptor *a,
    const QLowEnergyDescriptor *b) {
  return operator!=(*a, *b);
}

//  bool QLowEnergyDescriptor::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QLowEnergyDescriptor7isValidEv(
    const QLowEnergyDescriptor *self) {
  return self->isValid();
}

//  QByteArray QLowEnergyDescriptor::value() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK20QLowEnergyDescriptor5valueEv(
    const QLowEnergyDescriptor *self) {
  return new QByteArray(self->value());
}

//  QBluetoothUuid QLowEnergyDescriptor::uuid() const
extern "C" Q_DECL_EXPORT
QBluetoothUuid *ritual_ZNK20QLowEnergyDescriptor4uuidEv(
    const QLowEnergyDescriptor *self) {
  return new QBluetoothUuid(self->uuid());
}

//  QString QLowEnergyDescriptor::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QLowEnergyDescriptor4nameEv(
    const QLowEnergyDescriptor *self) {
  return new QString(self->name());
}

//  QBluetoothUuid::DescriptorType QLowEnergyDescriptor::type() const
extern "C" Q_DECL_EXPORT
QBluetoothUuid::DescriptorType ritual_ZNK20QLowEnergyDescriptor4typeEv(
    const QLowEnergyDescriptor *self) {
  return self->type();
}

//  QLowEnergyHandle QLowEnergyDescriptor::handle() const
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_ZNK20QLowEnergyDescriptor6handleEv(
    const QLowEnergyDescriptor *self) {
  return self->handle();
}

//  QLowEnergyHandle QLowEnergyDescriptor::characteristicHandle() const
extern "C" Q_DECL_EXPORT
QLowEnergyHandle ritual_ZNK20QLowEnergyDescriptor20characteristicHandleEv(
    const QLowEnergyDescriptor *self) {
  return self->characteristicHandle();
}

//  QLowEnergyDescriptor::QLowEnergyDescriptor(QSharedPointer<QLowEnergyServi
//      cePrivate> p, QLowEnergyHandle charHandle, QLowEnergyHandle
//      descHandle)
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptor *ritual_ZN20QLowEnergyDescriptorC1E14QSharedPointerI24QLowEnergyServicePrivateEtt(
    const QSharedPointer<QLowEnergyServicePrivate> *p,
    QLowEnergyHandle charHandle,
    QLowEnergyHandle descHandle) {
  return new QLowEnergyDescriptor(*p, charHandle, descHandle);
}

//  bool QLowEnergyDescriptor::equals(const QLowEnergyDescriptor &a, const
//      QLowEnergyDescriptor &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QLowEnergyDescriptor6equalsERKS_S1_(
    const QLowEnergyDescriptor *a,
    const QLowEnergyDescriptor *b) {
  return QLowEnergyDescriptor::equals(*a, *b);
}

//  QList<QLowEnergyDescriptor>::QList()
extern "C" Q_DECL_EXPORT
QList<QLowEnergyDescriptor> *ritual_list_make_QLowEnergyDescriptor() {
  return new QList<QLowEnergyDescriptor>();
}

//  void QList<QLowEnergyDescriptor>::append(const QLowEnergyDescriptor
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLowEnergyDescriptor(
    QList<QLowEnergyDescriptor> *self,
    const QLowEnergyDescriptor *element) {
  self->append(*element);
}

//  qsizetype QList<QLowEnergyDescriptor>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLowEnergyDescriptor(
    const QList<QLowEnergyDescriptor> *self) {
  return self->size();
}

//  const QLowEnergyDescriptor &QList<QLowEnergyDescriptor>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptor *ritual_list_at_QLowEnergyDescriptor(
    const QList<QLowEnergyDescriptor> *self,
    long long index) {
  return new QLowEnergyDescriptor(self->at(index));
}

//  QList<QLowEnergyDescriptor>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLowEnergyDescriptor(
    QList<QLowEnergyDescriptor> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLowEnergyDescriptorPrivate *
//      QLowEnergyDescriptor::data
extern "C" Q_DECL_EXPORT
QLowEnergyDescriptorPrivate *ritual_get_20QLowEnergyDescriptor4data(
    QLowEnergyDescriptor *self) {
  return self->data;
}

//  writes the data member QLowEnergyDescriptorPrivate *
//      QLowEnergyDescriptor::data
extern "C" Q_DECL_EXPORT
void ritual_set_20QLowEnergyDescriptor4data(
    QLowEnergyDescriptor *self,
    QLowEnergyDescriptorPrivate *value) {
  self->data = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtBluetooth/QtBluetooth>
#include <QtBluetooth/private/qlowenergyserviceprivate_p.h>

//  reads the data member QSharedPointer<QLowEnergyServicePrivate>
//      QLowEnergyDescriptor::d_ptr
extern "C" Q_DECL_EXPORT
QSharedPointer<QLowEnergyServicePrivate> *ritual_get_20QLowEnergyDescriptor5d_ptr(
    QLowEnergyDescriptor *self) {
  return new QSharedPointer<QLowEnergyServicePrivate>(self->d_ptr);
}

//  writes the data member QSharedPointer<QLowEnergyServicePrivate>
//      QLowEnergyDescriptor::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_20QLowEnergyDescriptor5d_ptr(
    QLowEnergyDescriptor *self,
    const QSharedPointer<QLowEnergyServicePrivate> *value) {
  self->d_ptr = value ? *value : QSharedPointer<QLowEnergyServicePrivate>();
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (get)
extern "C" Q_DECL_EXPORT
QLowEnergyServicePrivate *ritual_get_QLowEnergyDescriptor__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  return self->get();
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QLowEnergyServicePrivate> *ritual_share_QLowEnergyDescriptor__qsp_QLowEnergyServicePrivate(
    QLowEnergyServicePrivate *self) {
  return new QSharedPointer<QLowEnergyServicePrivate>(self);
}

//  a QSharedPointer<QLowEnergyServicePrivate> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QLowEnergyDescriptor__qsp_QLowEnergyServicePrivate(
    QSharedPointer<QLowEnergyServicePrivate> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLowEnergyDescriptor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLowEnergyDescriptor() {
  return new QMetaType(QMetaType::fromType<QLowEnergyDescriptor>());
}

//  the QMetaType of QList<QLowEnergyDescriptor>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLowEnergyDescriptor() {
  return new QMetaType(QMetaType::fromType<QList<QLowEnergyDescriptor>>());
}

//  the QMetaSequence of QList<QLowEnergyDescriptor>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLowEnergyDescriptor() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLowEnergyDescriptor>>());
}
