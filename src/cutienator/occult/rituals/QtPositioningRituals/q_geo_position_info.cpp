//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeopositioninfo.h, Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/qgeopositioninfo.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdebug.h>

//  QGeoPositionInfo::QGeoPositionInfo()
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZN16QGeoPositionInfoC1Ev() {
  return new QGeoPositionInfo();
}

//  QGeoPositionInfo::QGeoPositionInfo(const QGeoCoordinate &coordinate,
//      const QDateTime &updateTime)
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZN16QGeoPositionInfoC1ERK14QGeoCoordinateRK9QDateTime(
    const QGeoCoordinate *coordinate,
    const QDateTime *updateTime) {
  return new QGeoPositionInfo(*coordinate, *updateTime);
}

//  QGeoPositionInfo::QGeoPositionInfo(const QGeoPositionInfo &other)
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZN16QGeoPositionInfoC1ERKS_(
    const QGeoPositionInfo *other) {
  return new QGeoPositionInfo(*other);
}

//  QGeoPositionInfo::QGeoPositionInfo(QGeoPositionInfo &&other)
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZN16QGeoPositionInfoC1EOS_(
    QGeoPositionInfo *other) {
  return new QGeoPositionInfo(std::move(*other));
}

//  QGeoPositionInfo::QGeoPositionInfo(QGeoPositionInfoPrivate &dd)
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZN16QGeoPositionInfoC1ER23QGeoPositionInfoPrivate(
    QGeoPositionInfoPrivate *dd) {
  return new QGeoPositionInfo(*dd);
}

//  QGeoPositionInfo::~QGeoPositionInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPositionInfoD1Ev(QGeoPositionInfo *self) {
  delete self;
}

//  QGeoPositionInfo &QGeoPositionInfo::operator=(const QGeoPositionInfo
//      &other)
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZN16QGeoPositionInfoaSERKS_(
    QGeoPositionInfo *self,
    const QGeoPositionInfo *other) {
  return &(self->operator=(*other));
}

//  QGeoPositionInfo &QGeoPositionInfo::operator=(QGeoPositionInfo &&other)
extern "C" Q_DECL_EXPORT
QGeoPositionInfo *ritual_ZN16QGeoPositionInfoaSEOS_(
    QGeoPositionInfo *self,
    QGeoPositionInfo *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGeoPositionInfo::swap(QGeoPositionInfo &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPositionInfo4swapERS_(
    QGeoPositionInfo *self,
    QGeoPositionInfo *other) {
  self->swap(*other);
}

//  bool operator==(const QGeoPositionInfo &lhs, const QGeoPositionInfo &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK16QGeoPositionInfoS1_(
    const QGeoPositionInfo *lhs,
    const QGeoPositionInfo *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGeoPositionInfo &lhs, const QGeoPositionInfo &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK16QGeoPositionInfoS1_(
    const QGeoPositionInfo *lhs,
    const QGeoPositionInfo *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool QGeoPositionInfo::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoPositionInfo7isValidEv(const QGeoPositionInfo *self) {
  return self->isValid();
}

//  void QGeoPositionInfo::setTimestamp(const QDateTime &timestamp)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPositionInfo12setTimestampERK9QDateTime(
    QGeoPositionInfo *self,
    const QDateTime *timestamp) {
  self->setTimestamp(*timestamp);
}

//  QDateTime QGeoPositionInfo::timestamp() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK16QGeoPositionInfo9timestampEv(
    const QGeoPositionInfo *self) {
  return new QDateTime(self->timestamp());
}

//  void QGeoPositionInfo::setCoordinate(const QGeoCoordinate &coordinate)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPositionInfo13setCoordinateERK14QGeoCoordinate(
    QGeoPositionInfo *self,
    const QGeoCoordinate *coordinate) {
  self->setCoordinate(*coordinate);
}

//  QGeoCoordinate QGeoPositionInfo::coordinate() const
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_ZNK16QGeoPositionInfo10coordinateEv(
    const QGeoPositionInfo *self) {
  return new QGeoCoordinate(self->coordinate());
}

//  void QGeoPositionInfo::setAttribute(Attribute attribute, qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPositionInfo12setAttributeENS_9AttributeEd(
    QGeoPositionInfo *self,
    QGeoPositionInfo::Attribute attribute,
    qreal value) {
  self->setAttribute(attribute, value);
}

//  qreal QGeoPositionInfo::attribute(Attribute attribute) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QGeoPositionInfo9attributeENS_9AttributeE(
    const QGeoPositionInfo *self,
    QGeoPositionInfo::Attribute attribute) {
  return self->attribute(attribute);
}

//  void QGeoPositionInfo::removeAttribute(Attribute attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPositionInfo15removeAttributeENS_9AttributeE(
    QGeoPositionInfo *self,
    QGeoPositionInfo::Attribute attribute) {
  self->removeAttribute(attribute);
}

//  bool QGeoPositionInfo::hasAttribute(Attribute attribute) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QGeoPositionInfo12hasAttributeENS_9AttributeE(
    const QGeoPositionInfo *self,
    QGeoPositionInfo::Attribute attribute) {
  return self->hasAttribute(attribute);
}

//  void QGeoPositionInfo::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoPositionInfo6detachEv(QGeoPositionInfo *self) {
  self->detach();
}

//  bool QGeoPositionInfo::equals(const QGeoPositionInfo &lhs, const
//      QGeoPositionInfo &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QGeoPositionInfo6equalsERKS_S1_(
    const QGeoPositionInfo *lhs,
    const QGeoPositionInfo *rhs) {
  return QGeoPositionInfo::equals(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QGeoPositionInfo &info)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK16QGeoPositionInfo(
    const QDebug *dbg,
    const QGeoPositionInfo *info) {
  return new QDebug(operator<<(*dbg, *info));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug QGeoPositionInfo::debugStreaming(QDebug dbg, const
//      QGeoPositionInfo &info)
extern "C" Q_DECL_EXPORT
QDebug *ritual_ZN16QGeoPositionInfo14debugStreamingE6QDebugRKS_(
    const QDebug *dbg,
    const QGeoPositionInfo *info) {
  return new QDebug(QGeoPositionInfo::debugStreaming(*dbg, *info));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, const QGeoPositionInfo
//      &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK16QGeoPositionInfo(
    QDataStream *stream,
    const QGeoPositionInfo *info) {
  return &(operator<<(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QGeoPositionInfo &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR16QGeoPositionInfo(
    QDataStream *stream,
    QGeoPositionInfo *info) {
  return &(operator>>(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoPositionInfo::dataStreamOut(QDataStream &stream, const
//      QGeoPositionInfo &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN16QGeoPositionInfo13dataStreamOutER11QDataStreamRKS_(
    QDataStream *stream,
    const QGeoPositionInfo *info) {
  return &(QGeoPositionInfo::dataStreamOut(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoPositionInfo::dataStreamIn(QDataStream &stream,
//      QGeoPositionInfo &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN16QGeoPositionInfo12dataStreamInER11QDataStreamRS_(
    QDataStream *stream,
    QGeoPositionInfo *info) {
  return &(QGeoPositionInfo::dataStreamIn(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, QGeoPositionInfo::Attribute
//      attr)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamN16QGeoPositionInfo9AttributeE(
    QDataStream *stream,
    QGeoPositionInfo::Attribute attr) {
  return &(operator<<(*stream, attr));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QGeoPositionInfo::Attribute
//      &attr)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamRN16QGeoPositionInfo9AttributeE(
    QDataStream *stream,
    QGeoPositionInfo::Attribute *attr) {
  return &(operator>>(*stream, *attr));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoPositionInfo::dataStreamOut(QDataStream &stream,
//      QGeoPositionInfo::Attribute attr)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN16QGeoPositionInfo13dataStreamOutER11QDataStreamNS_9AttributeE(
    QDataStream *stream,
    QGeoPositionInfo::Attribute attr) {
  return &(QGeoPositionInfo::dataStreamOut(*stream, attr));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoPositionInfo::dataStreamIn(QDataStream &stream,
//      QGeoPositionInfo::Attribute &attr)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN16QGeoPositionInfo12dataStreamInER11QDataStreamRNS_9AttributeE(
    QDataStream *stream,
    QGeoPositionInfo::Attribute *attr) {
  return &(QGeoPositionInfo::dataStreamIn(*stream, *attr));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QGeoPositionInfo::Attribute, qreal>:
//      QHash<QGeoPositionInfo::Attribute, qreal>()
extern "C" Q_DECL_EXPORT
QHash<QGeoPositionInfo::Attribute, qreal> *ritual_map_make_QHash_QGeoPositionInfo__Attribute_qreal() {
  return new QHash<QGeoPositionInfo::Attribute, qreal>();
}

//  QHash<QGeoPositionInfo::Attribute, qreal>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QGeoPositionInfo__Attribute_qreal(
    QHash<QGeoPositionInfo::Attribute, qreal> *self,
    QGeoPositionInfo::Attribute key,
    qreal value) {
  self->insert(key, value);
}

//  QHash<QGeoPositionInfo::Attribute, qreal>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QGeoPositionInfo__Attribute_qreal(
    const QHash<QGeoPositionInfo::Attribute, qreal> *self) {
  return self->size();
}

//  QHash<QGeoPositionInfo::Attribute, qreal>: the key at a place
extern "C" Q_DECL_EXPORT
QGeoPositionInfo::Attribute ritual_map_key_QHash_QGeoPositionInfo__Attribute_qreal(
    const QHash<QGeoPositionInfo::Attribute, qreal> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QGeoPositionInfo::Attribute, qreal>: the value at a place
extern "C" Q_DECL_EXPORT
qreal ritual_map_value_QHash_QGeoPositionInfo__Attribute_qreal(
    const QHash<QGeoPositionInfo::Attribute, qreal> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QGeoPositionInfo::Attribute, qreal>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QGeoPositionInfo__Attribute_qreal(
    const QHash<QGeoPositionInfo::Attribute, qreal> *self,
    QGeoPositionInfo::Attribute key) {
  return self->contains(key);
}

//  QHash<QGeoPositionInfo::Attribute, qreal>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
qreal ritual_map_get_QHash_QGeoPositionInfo__Attribute_qreal(
    const QHash<QGeoPositionInfo::Attribute, qreal> *self,
    QGeoPositionInfo::Attribute key) {
  return self->value(key);
}

//  QHash<QGeoPositionInfo::Attribute, qreal>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QGeoPositionInfo__Attribute_qreal(
    QHash<QGeoPositionInfo::Attribute, qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoPositionInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPositionInfo() {
  return new QMetaType(QMetaType::fromType<QGeoPositionInfo>());
}

//  the QMetaType of QHash<QGeoPositionInfo::Attribute, qreal>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QGeoPositionInfo__Attribute_qreal() {
  return new QMetaType(QMetaType::fromType<QHash<QGeoPositionInfo::Attribute, qreal>>());
}

//  the QMetaAssociation of QHash<QGeoPositionInfo::Attribute, qreal>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QGeoPositionInfo__Attribute_qreal() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QGeoPositionInfo::Attribute, qreal>>());
}
