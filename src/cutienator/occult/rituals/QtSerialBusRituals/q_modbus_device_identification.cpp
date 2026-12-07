//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qmodbusdeviceidentification.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSerialBus/qmodbusdeviceidentification.h>
#include <QtCore/qbytearray.h>
#include <QtCore/QList>

//  QModbusDeviceIdentification::QModbusDeviceIdentification()
extern "C" Q_DECL_EXPORT
QModbusDeviceIdentification *ritual_ZN27QModbusDeviceIdentificationC1Ev() {
  return new QModbusDeviceIdentification();
}

//  bool QModbusDeviceIdentification::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QModbusDeviceIdentification7isValidEv(
    const QModbusDeviceIdentification *self) {
  return self->isValid();
}

//  QList<int> QModbusDeviceIdentification::objectIds() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK27QModbusDeviceIdentification9objectIdsEv(
    const QModbusDeviceIdentification *self) {
  return new QList<int>(self->objectIds());
}

//  void QModbusDeviceIdentification::remove(uint objectId)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QModbusDeviceIdentification6removeEj(
    QModbusDeviceIdentification *self,
    uint objectId) {
  self->remove(objectId);
}

//  bool QModbusDeviceIdentification::contains(uint objectId) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QModbusDeviceIdentification8containsEj(
    const QModbusDeviceIdentification *self,
    uint objectId) {
  return self->contains(objectId);
}

//  bool QModbusDeviceIdentification::insert(uint objectId, const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QModbusDeviceIdentification6insertEjRK10QByteArray(
    QModbusDeviceIdentification *self,
    uint objectId,
    const QByteArray *data) {
  return self->insert(objectId, *data);
}

//  QByteArray QModbusDeviceIdentification::value(uint objectId) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK27QModbusDeviceIdentification5valueEj(
    const QModbusDeviceIdentification *self,
    uint objectId) {
  return new QByteArray(self->value(objectId));
}

//  ConformityLevel QModbusDeviceIdentification::conformityLevel() const
extern "C" Q_DECL_EXPORT
QModbusDeviceIdentification::ConformityLevel ritual_ZNK27QModbusDeviceIdentification15conformityLevelEv(
    const QModbusDeviceIdentification *self) {
  return self->conformityLevel();
}

//  void QModbusDeviceIdentification::setConformityLevel(ConformityLevel
//      level)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QModbusDeviceIdentification18setConformityLevelENS_15ConformityLevelE(
    QModbusDeviceIdentification *self,
    QModbusDeviceIdentification::ConformityLevel level) {
  self->setConformityLevel(level);
}

//  QModbusDeviceIdentification
//      QModbusDeviceIdentification::fromByteArray(const QByteArray &ba)
extern "C" Q_DECL_EXPORT
QModbusDeviceIdentification *ritual_ZN27QModbusDeviceIdentification13fromByteArrayERK10QByteArray(
    const QByteArray *ba) {
  return new QModbusDeviceIdentification(
      QModbusDeviceIdentification::fromByteArray(
          *ba));
}

//  QModbusDeviceIdentification::~QModbusDeviceIdentification()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QModbusDeviceIdentificationD1Ev(
    QModbusDeviceIdentification *self) {
  delete self;
}

//  a QList<int> a ritual of QModbusDeviceIdentification gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QModbusDeviceIdentification__QList_int(QList<int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QModbusDeviceIdentification::QModbusDeviceIdentification(const
//      QModbusDeviceIdentification &other)
extern "C" Q_DECL_EXPORT
QModbusDeviceIdentification *ritual_ZN27QModbusDeviceIdentificationC1ERKS_(
    const QModbusDeviceIdentification *other) {
  return new QModbusDeviceIdentification(*other);
}

//  reads the data member QMap<int, QByteArray>
//      QModbusDeviceIdentification::m_objects
extern "C" Q_DECL_EXPORT
QMap<int, QByteArray> *ritual_get_27QModbusDeviceIdentification9m_objects(
    QModbusDeviceIdentification *self) {
  return &self->m_objects;
}

//  writes the data member QMap<int, QByteArray>
//      QModbusDeviceIdentification::m_objects
extern "C" Q_DECL_EXPORT
void ritual_set_27QModbusDeviceIdentification9m_objects(
    QModbusDeviceIdentification *self,
    const QMap<int, QByteArray> *value) {
  self->m_objects = *value;
}

//  reads the data member ConformityLevel
//      QModbusDeviceIdentification::m_conformityLevel
extern "C" Q_DECL_EXPORT
QModbusDeviceIdentification::ConformityLevel ritual_get_27QModbusDeviceIdentification17m_conformityLevel(
    QModbusDeviceIdentification *self) {
  return self->m_conformityLevel;
}

//  writes the data member ConformityLevel
//      QModbusDeviceIdentification::m_conformityLevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QModbusDeviceIdentification17m_conformityLevel(
    QModbusDeviceIdentification *self,
    QModbusDeviceIdentification::ConformityLevel value) {
  self->m_conformityLevel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QModbusDeviceIdentification, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusDeviceIdentification() {
  return new QMetaType(QMetaType::fromType<QModbusDeviceIdentification>());
}
