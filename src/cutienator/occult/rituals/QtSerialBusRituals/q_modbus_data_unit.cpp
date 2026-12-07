//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qmodbusdataunit.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qmodbusdataunit.h>
#include <QtCore/QList>

//  QModbusDataUnit::QModbusDataUnit()
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_ZN15QModbusDataUnitC1Ev() {
  return new QModbusDataUnit();
}

//  QModbusDataUnit::QModbusDataUnit(RegisterType type)
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_ZN15QModbusDataUnitC1ENS_12RegisterTypeE(
    QModbusDataUnit::RegisterType type) {
  return new QModbusDataUnit(type);
}

//  QModbusDataUnit::QModbusDataUnit(RegisterType type, int newStartAddress,
//      quint16 newValueCount)
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_ZN15QModbusDataUnitC1ENS_12RegisterTypeEit(
    QModbusDataUnit::RegisterType type,
    int newStartAddress,
    quint16 newValueCount) {
  return new QModbusDataUnit(type, newStartAddress, newValueCount);
}

//  QModbusDataUnit::QModbusDataUnit(RegisterType type, int newStartAddress,
//      const QList<quint16> &newValues)
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_ZN15QModbusDataUnitC1ENS_12RegisterTypeEiRK5QListItE(
    QModbusDataUnit::RegisterType type,
    int newStartAddress,
    const QList<quint16> *newValues) {
  return new QModbusDataUnit(type, newStartAddress, *newValues);
}

//  RegisterType QModbusDataUnit::registerType() const
extern "C" Q_DECL_EXPORT
QModbusDataUnit::RegisterType ritual_ZNK15QModbusDataUnit12registerTypeEv(
    const QModbusDataUnit *self) {
  return self->registerType();
}

//  void QModbusDataUnit::setRegisterType(RegisterType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusDataUnit15setRegisterTypeENS_12RegisterTypeE(
    QModbusDataUnit *self,
    QModbusDataUnit::RegisterType type) {
  self->setRegisterType(type);
}

//  int QModbusDataUnit::startAddress() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QModbusDataUnit12startAddressEv(
    const QModbusDataUnit *self) {
  return self->startAddress();
}

//  void QModbusDataUnit::setStartAddress(int newAddress)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusDataUnit15setStartAddressEi(
    QModbusDataUnit *self,
    int newAddress) {
  self->setStartAddress(newAddress);
}

//  QList<quint16> QModbusDataUnit::values() const
extern "C" Q_DECL_EXPORT
QList<quint16> *ritual_ZNK15QModbusDataUnit6valuesEv(
    const QModbusDataUnit *self) {
  return new QList<quint16>(self->values());
}

//  void QModbusDataUnit::setValues(const QList<quint16> &newValues)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusDataUnit9setValuesERK5QListItE(
    QModbusDataUnit *self,
    const QList<quint16> *newValues) {
  self->setValues(*newValues);
}

//  qsizetype QModbusDataUnit::valueCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QModbusDataUnit10valueCountEv(
    const QModbusDataUnit *self) {
  return self->valueCount();
}

//  void QModbusDataUnit::setValueCount(qsizetype newCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusDataUnit13setValueCountEx(
    QModbusDataUnit *self,
    qsizetype newCount) {
  self->setValueCount(newCount);
}

//  void QModbusDataUnit::setValue(qsizetype index, quint16 newValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusDataUnit8setValueExt(
    QModbusDataUnit *self,
    qsizetype index,
    quint16 newValue) {
  self->setValue(index, newValue);
}

//  quint16 QModbusDataUnit::value(qsizetype index) const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK15QModbusDataUnit5valueEx(
    const QModbusDataUnit *self,
    qsizetype index) {
  return self->value(index);
}

//  bool QModbusDataUnit::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QModbusDataUnit7isValidEv(const QModbusDataUnit *self) {
  return self->isValid();
}

//  QModbusDataUnit::~QModbusDataUnit()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusDataUnitD1Ev(QModbusDataUnit *self) {
  delete self;
}

//  a QList<quint16> a ritual of QModbusDataUnit gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QModbusDataUnit__QList_quint16(QList<quint16> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QModbusDataUnit::QModbusDataUnit(const QModbusDataUnit &other)
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_ZN15QModbusDataUnitC1ERKS_(
    const QModbusDataUnit *other) {
  return new QModbusDataUnit(*other);
}

//  reads the data member RegisterType QModbusDataUnit::m_type
extern "C" Q_DECL_EXPORT
QModbusDataUnit::RegisterType ritual_get_15QModbusDataUnit6m_type(
    QModbusDataUnit *self) {
  return self->m_type;
}

//  writes the data member RegisterType QModbusDataUnit::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_15QModbusDataUnit6m_type(
    QModbusDataUnit *self,
    QModbusDataUnit::RegisterType value) {
  self->m_type = value;
}

//  reads the data member int QModbusDataUnit::m_startAddress
extern "C" Q_DECL_EXPORT
int ritual_get_15QModbusDataUnit14m_startAddress(QModbusDataUnit *self) {
  return self->m_startAddress;
}

//  writes the data member int QModbusDataUnit::m_startAddress
extern "C" Q_DECL_EXPORT
void ritual_set_15QModbusDataUnit14m_startAddress(
    QModbusDataUnit *self,
    int value) {
  self->m_startAddress = value;
}

//  reads the data member QList<quint16> QModbusDataUnit::m_values
extern "C" Q_DECL_EXPORT
QList<unsigned short> *ritual_get_15QModbusDataUnit8m_values(
    QModbusDataUnit *self) {
  return &self->m_values;
}

//  writes the data member QList<quint16> QModbusDataUnit::m_values
extern "C" Q_DECL_EXPORT
void ritual_set_15QModbusDataUnit8m_values(
    QModbusDataUnit *self,
    const QList<unsigned short> *value) {
  self->m_values = *value;
}

//  reads the data member qsizetype QModbusDataUnit::m_valueCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_15QModbusDataUnit12m_valueCount(QModbusDataUnit *self) {
  return self->m_valueCount;
}

//  writes the data member qsizetype QModbusDataUnit::m_valueCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QModbusDataUnit12m_valueCount(
    QModbusDataUnit *self,
    qsizetype value) {
  self->m_valueCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>:
//      QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>()
extern "C" Q_DECL_EXPORT
QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *ritual_map_make_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit() {
  return new QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>();
}

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit(
    QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *self,
    QModbusDataUnit::RegisterType key,
    const QModbusDataUnit *value) {
  self->insert(key, *value);
}

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit(
    const QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *self) {
  return self->size();
}

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>: the key at a place
extern "C" Q_DECL_EXPORT
QModbusDataUnit::RegisterType ritual_map_key_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit(
    const QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_map_value_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit(
    const QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *self,
    long long index) {
  return new QModbusDataUnit(*std::next(self->constBegin(), index));
}

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>: contains(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit(
    const QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *self,
    QModbusDataUnit::RegisterType key) {
  return self->contains(key);
}

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_map_get_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit(
    const QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *self,
    QModbusDataUnit::RegisterType key) {
  return new QModbusDataUnit(self->value(key));
}

//  QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit(
    QMap<QModbusDataUnit::RegisterType, QModbusDataUnit> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QModbusDataUnit, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusDataUnit() {
  return new QMetaType(QMetaType::fromType<QModbusDataUnit>());
}

//  the QMetaType of QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit() {
  return new QMetaType(QMetaType::fromType<QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>>());
}

//  the QMetaAssociation of QMap<QModbusDataUnit::RegisterType,
//      QModbusDataUnit>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QModbusDataUnit__RegisterType_QModbusDataUnit() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QModbusDataUnit::RegisterType, QModbusDataUnit>>());
}
