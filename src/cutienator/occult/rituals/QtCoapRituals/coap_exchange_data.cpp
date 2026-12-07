//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapprotocol_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapprotocol_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  CoapExchangeData::~CoapExchangeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16CoapExchangeDataD1Ev(CoapExchangeData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CoapExchangeData::CoapExchangeData()
extern "C" Q_DECL_EXPORT
CoapExchangeData *ritual_ZN16CoapExchangeDataC1Ev() {
  return new CoapExchangeData();
}

//  CoapExchangeData::CoapExchangeData(const CoapExchangeData &other)
extern "C" Q_DECL_EXPORT
CoapExchangeData *ritual_ZN16CoapExchangeDataC1ERKS_(
    const CoapExchangeData *other) {
  return new CoapExchangeData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMap<QByteArray, CoapExchangeData>: QMap<QByteArray, CoapExchangeData>()
extern "C" Q_DECL_EXPORT
QMap<QByteArray, CoapExchangeData> *ritual_map_make_QMap_QByteArray_CoapExchangeData() {
  return new QMap<QByteArray, CoapExchangeData>();
}

//  QMap<QByteArray, CoapExchangeData>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QByteArray_CoapExchangeData(
    QMap<QByteArray, CoapExchangeData> *self,
    const QByteArray *key,
    const CoapExchangeData *value) {
  self->insert(*key, *value);
}

//  QMap<QByteArray, CoapExchangeData>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QByteArray_CoapExchangeData(
    const QMap<QByteArray, CoapExchangeData> *self) {
  return self->size();
}

//  QMap<QByteArray, CoapExchangeData>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QMap_QByteArray_CoapExchangeData(
    const QMap<QByteArray, CoapExchangeData> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QMap<QByteArray, CoapExchangeData>: the value at a place
extern "C" Q_DECL_EXPORT
CoapExchangeData *ritual_map_value_QMap_QByteArray_CoapExchangeData(
    const QMap<QByteArray, CoapExchangeData> *self,
    long long index) {
  return new CoapExchangeData(*std::next(self->constBegin(), index));
}

//  QMap<QByteArray, CoapExchangeData>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QByteArray_CoapExchangeData(
    const QMap<QByteArray, CoapExchangeData> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QMap<QByteArray, CoapExchangeData>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
CoapExchangeData *ritual_map_get_QMap_QByteArray_CoapExchangeData(
    const QMap<QByteArray, CoapExchangeData> *self,
    const QByteArray *key) {
  return new CoapExchangeData(self->value(*key));
}

//  QMap<QByteArray, CoapExchangeData>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QByteArray_CoapExchangeData(
    QMap<QByteArray, CoapExchangeData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCoap/qcoapreply.h>
#include <QtCoap/private/qcoapinternalrequest_p.h>

//  reads the data member QPointer<QCoapReply> CoapExchangeData::userReply
extern "C" Q_DECL_EXPORT
QCoapReply *ritual_get_16CoapExchangeData9userReply(CoapExchangeData *self) {
  return (self->userReply).data();
}

//  writes the data member QPointer<QCoapReply> CoapExchangeData::userReply
extern "C" Q_DECL_EXPORT
void ritual_set_16CoapExchangeData9userReply(
    CoapExchangeData *self,
    QCoapReply *value) {
  self->userReply = QPointer<QCoapReply>(value);
}

//  reads the data member QSharedPointer<QCoapInternalRequest>
//      CoapExchangeData::request
extern "C" Q_DECL_EXPORT
QSharedPointer<QCoapInternalRequest> *ritual_get_16CoapExchangeData7request(
    CoapExchangeData *self) {
  return new QSharedPointer<QCoapInternalRequest>(self->request);
}

//  writes the data member QSharedPointer<QCoapInternalRequest>
//      CoapExchangeData::request
extern "C" Q_DECL_EXPORT
void ritual_set_16CoapExchangeData7request(
    CoapExchangeData *self,
    const QSharedPointer<QCoapInternalRequest> *value) {
  self->request = value ? *value : QSharedPointer<QCoapInternalRequest>();
}

//  a QSharedPointer<QCoapInternalRequest> Python holds (get)
extern "C" Q_DECL_EXPORT
QCoapInternalRequest *ritual_get_CoapExchangeData__qsp_QCoapInternalRequest(
    QSharedPointer<QCoapInternalRequest> *self) {
  return self->get();
}

//  a QSharedPointer<QCoapInternalRequest> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QCoapInternalRequest> *ritual_share_CoapExchangeData__qsp_QCoapInternalRequest(
    QCoapInternalRequest *self) {
  return new QSharedPointer<QCoapInternalRequest>(self);
}

//  a QSharedPointer<QCoapInternalRequest> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_CoapExchangeData__qsp_QCoapInternalRequest(
    QSharedPointer<QCoapInternalRequest> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CoapExchangeData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CoapExchangeData() {
  return new QMetaType(QMetaType::fromType<CoapExchangeData>());
}

//  the QMetaType of QMap<QByteArray, CoapExchangeData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QByteArray_CoapExchangeData() {
  return new QMetaType(QMetaType::fromType<QMap<QByteArray, CoapExchangeData>>());
}

//  the QMetaAssociation of QMap<QByteArray, CoapExchangeData>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QByteArray_CoapExchangeData() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QByteArray, CoapExchangeData>>());
}
