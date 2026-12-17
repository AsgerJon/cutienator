//  Written by hand on 2026-12-07, whole: the rituals of Qt's map
//  'QHash<quint32, QOpcUa::UaStatusCode>', which
//  "QHash['quint32', QOpcUa.UaStatusCode]" gives, for
//  QOpcUaMonitoringParameters.failedTriggeredItemsStatus and
//  setFailedTriggeredItemsStatus. Qt declares the enum in its namespace
//  'QOpcUa' and in no class, so no ritual file of a class holds them:
//  RitualGenerator's MapExpert writes the rituals of a map into the ritual
//  file of the class or enum of its values. These are its rituals in that
//  shape. A key crosses as an 'unsigned int' and a value as its number,
//  an 'unsigned int' too: Qt declares 'enum UaStatusCode : quint32', and
//  'unsigned int' is as wide as quint32 on every system.
#include <QtOpcUa/qopcuatype.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<quint32, QOpcUa::UaStatusCode>: QHash()
extern "C" Q_DECL_EXPORT
QHash<quint32, QOpcUa::UaStatusCode> *
ritual_cute_ua_status_code_hash_make() {
  return new QHash<quint32, QOpcUa::UaStatusCode>();
}

//  the QMetaType of QHash<quint32, QOpcUa::UaStatusCode>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_ua_status_code_hash_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QHash<quint32, QOpcUa::UaStatusCode>>());
}

//  the QMetaAssociation of QHash<quint32, QOpcUa::UaStatusCode>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_cute_ua_status_code_hash_meta_association() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<
      QHash<quint32, QOpcUa::UaStatusCode>>());
}

//  QHash<quint32, QOpcUa::UaStatusCode>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_ua_status_code_hash_put(
    QHash<quint32, QOpcUa::UaStatusCode> *self,
    unsigned int key,
    unsigned int value) {
  self->insert(quint32(key), static_cast<QOpcUa::UaStatusCode>(value));
}

//  QHash<quint32, QOpcUa::UaStatusCode>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_ua_status_code_hash_size(
    const QHash<quint32, QOpcUa::UaStatusCode> *self) {
  return self->size();
}

//  QHash<quint32, QOpcUa::UaStatusCode>: the key at a place
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_ua_status_code_hash_key(
    const QHash<quint32, QOpcUa::UaStatusCode> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<quint32, QOpcUa::UaStatusCode>: the value at a place
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_ua_status_code_hash_value(
    const QHash<quint32, QOpcUa::UaStatusCode> *self,
    long long index) {
  return static_cast<unsigned int>(*std::next(self->constBegin(), index));
}

//  QHash<quint32, QOpcUa::UaStatusCode>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_ua_status_code_hash_has(
    const QHash<quint32, QOpcUa::UaStatusCode> *self,
    unsigned int key) {
  return self->contains(quint32(key));
}

//  QHash<quint32, QOpcUa::UaStatusCode>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_ua_status_code_hash_get(
    const QHash<quint32, QOpcUa::UaStatusCode> *self,
    unsigned int key) {
  return static_cast<unsigned int>(self->value(quint32(key)));
}

//  QHash<quint32, QOpcUa::UaStatusCode>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_cute_ua_status_code_hash_drop(
    QHash<quint32, QOpcUa::UaStatusCode> *self) {
  delete self;
}
