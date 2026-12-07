//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/qgeosatelliteinfo.h, Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/qgeosatelliteinfo.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  QGeoSatelliteInfo::QGeoSatelliteInfo()
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo *ritual_ZN17QGeoSatelliteInfoC1Ev() {
  return new QGeoSatelliteInfo();
}

//  QGeoSatelliteInfo::QGeoSatelliteInfo(const QGeoSatelliteInfo &other)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo *ritual_ZN17QGeoSatelliteInfoC1ERKS_(
    const QGeoSatelliteInfo *other) {
  return new QGeoSatelliteInfo(*other);
}

//  QGeoSatelliteInfo::QGeoSatelliteInfo(QGeoSatelliteInfoPrivate &dd)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo *ritual_ZN17QGeoSatelliteInfoC1ER24QGeoSatelliteInfoPrivate(
    QGeoSatelliteInfoPrivate *dd) {
  return new QGeoSatelliteInfo(*dd);
}

//  QGeoSatelliteInfo::QGeoSatelliteInfo(QGeoSatelliteInfo &&other)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo *ritual_ZN17QGeoSatelliteInfoC1EOS_(
    QGeoSatelliteInfo *other) {
  return new QGeoSatelliteInfo(std::move(*other));
}

//  QGeoSatelliteInfo::~QGeoSatelliteInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfoD1Ev(QGeoSatelliteInfo *self) {
  delete self;
}

//  QGeoSatelliteInfo &QGeoSatelliteInfo::operator=(const QGeoSatelliteInfo
//      &other)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo *ritual_ZN17QGeoSatelliteInfoaSERKS_(
    QGeoSatelliteInfo *self,
    const QGeoSatelliteInfo *other) {
  return &(self->operator=(*other));
}

//  QGeoSatelliteInfo &QGeoSatelliteInfo::operator=(QGeoSatelliteInfo
//      &&other)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo *ritual_ZN17QGeoSatelliteInfoaSEOS_(
    QGeoSatelliteInfo *self,
    QGeoSatelliteInfo *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QGeoSatelliteInfo::swap(QGeoSatelliteInfo &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfo4swapERS_(
    QGeoSatelliteInfo *self,
    QGeoSatelliteInfo *other) {
  self->swap(*other);
}

//  bool operator==(const QGeoSatelliteInfo &lhs, const QGeoSatelliteInfo
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK17QGeoSatelliteInfoS1_(
    const QGeoSatelliteInfo *lhs,
    const QGeoSatelliteInfo *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QGeoSatelliteInfo &lhs, const QGeoSatelliteInfo
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK17QGeoSatelliteInfoS1_(
    const QGeoSatelliteInfo *lhs,
    const QGeoSatelliteInfo *rhs) {
  return operator!=(*lhs, *rhs);
}

//  void QGeoSatelliteInfo::setSatelliteSystem(SatelliteSystem system)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfo18setSatelliteSystemENS_15SatelliteSystemE(
    QGeoSatelliteInfo *self,
    QGeoSatelliteInfo::SatelliteSystem system) {
  self->setSatelliteSystem(system);
}

//  SatelliteSystem QGeoSatelliteInfo::satelliteSystem() const
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo::SatelliteSystem ritual_ZNK17QGeoSatelliteInfo15satelliteSystemEv(
    const QGeoSatelliteInfo *self) {
  return self->satelliteSystem();
}

//  void QGeoSatelliteInfo::setSatelliteIdentifier(int satId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfo22setSatelliteIdentifierEi(
    QGeoSatelliteInfo *self,
    int satId) {
  self->setSatelliteIdentifier(satId);
}

//  int QGeoSatelliteInfo::satelliteIdentifier() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QGeoSatelliteInfo19satelliteIdentifierEv(
    const QGeoSatelliteInfo *self) {
  return self->satelliteIdentifier();
}

//  void QGeoSatelliteInfo::setSignalStrength(int signalStrength)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfo17setSignalStrengthEi(
    QGeoSatelliteInfo *self,
    int signalStrength) {
  self->setSignalStrength(signalStrength);
}

//  int QGeoSatelliteInfo::signalStrength() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QGeoSatelliteInfo14signalStrengthEv(
    const QGeoSatelliteInfo *self) {
  return self->signalStrength();
}

//  void QGeoSatelliteInfo::setAttribute(Attribute attribute, qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfo12setAttributeENS_9AttributeEd(
    QGeoSatelliteInfo *self,
    QGeoSatelliteInfo::Attribute attribute,
    qreal value) {
  self->setAttribute(attribute, value);
}

//  qreal QGeoSatelliteInfo::attribute(Attribute attribute) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QGeoSatelliteInfo9attributeENS_9AttributeE(
    const QGeoSatelliteInfo *self,
    QGeoSatelliteInfo::Attribute attribute) {
  return self->attribute(attribute);
}

//  void QGeoSatelliteInfo::removeAttribute(Attribute attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfo15removeAttributeENS_9AttributeE(
    QGeoSatelliteInfo *self,
    QGeoSatelliteInfo::Attribute attribute) {
  self->removeAttribute(attribute);
}

//  bool QGeoSatelliteInfo::hasAttribute(Attribute attribute) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QGeoSatelliteInfo12hasAttributeENS_9AttributeE(
    const QGeoSatelliteInfo *self,
    QGeoSatelliteInfo::Attribute attribute) {
  return self->hasAttribute(attribute);
}

//  void QGeoSatelliteInfo::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoSatelliteInfo6detachEv(QGeoSatelliteInfo *self) {
  self->detach();
}

//  bool QGeoSatelliteInfo::equals(const QGeoSatelliteInfo &lhs, const
//      QGeoSatelliteInfo &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QGeoSatelliteInfo6equalsERKS_S1_(
    const QGeoSatelliteInfo *lhs,
    const QGeoSatelliteInfo *rhs) {
  return QGeoSatelliteInfo::equals(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QGeoSatelliteInfo &info)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK17QGeoSatelliteInfo(
    const QDebug *dbg,
    const QGeoSatelliteInfo *info) {
  return new QDebug(operator<<(*dbg, *info));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug QGeoSatelliteInfo::debugStreaming(QDebug dbg, const
//      QGeoSatelliteInfo &info)
extern "C" Q_DECL_EXPORT
QDebug *ritual_ZN17QGeoSatelliteInfo14debugStreamingE6QDebugRKS_(
    const QDebug *dbg,
    const QGeoSatelliteInfo *info) {
  return new QDebug(QGeoSatelliteInfo::debugStreaming(*dbg, *info));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &stream, const QGeoSatelliteInfo
//      &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK17QGeoSatelliteInfo(
    QDataStream *stream,
    const QGeoSatelliteInfo *info) {
  return &(operator<<(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &stream, QGeoSatelliteInfo &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR17QGeoSatelliteInfo(
    QDataStream *stream,
    QGeoSatelliteInfo *info) {
  return &(operator>>(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoSatelliteInfo::dataStreamOut(QDataStream &stream, const
//      QGeoSatelliteInfo &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN17QGeoSatelliteInfo13dataStreamOutER11QDataStreamRKS_(
    QDataStream *stream,
    const QGeoSatelliteInfo *info) {
  return &(QGeoSatelliteInfo::dataStreamOut(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &QGeoSatelliteInfo::dataStreamIn(QDataStream &stream,
//      QGeoSatelliteInfo &info)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN17QGeoSatelliteInfo12dataStreamInER11QDataStreamRS_(
    QDataStream *stream,
    QGeoSatelliteInfo *info) {
  return &(QGeoSatelliteInfo::dataStreamIn(*stream, *info));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QList<QGeoSatelliteInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QGeoSatelliteInfo> *ritual_list_make_QGeoSatelliteInfo() {
  return new QList<QGeoSatelliteInfo>();
}

//  void QList<QGeoSatelliteInfo>::append(const QGeoSatelliteInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGeoSatelliteInfo(
    QList<QGeoSatelliteInfo> *self,
    const QGeoSatelliteInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QGeoSatelliteInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGeoSatelliteInfo(
    const QList<QGeoSatelliteInfo> *self) {
  return self->size();
}

//  const QGeoSatelliteInfo &QList<QGeoSatelliteInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo *ritual_list_at_QGeoSatelliteInfo(
    const QList<QGeoSatelliteInfo> *self,
    long long index) {
  return new QGeoSatelliteInfo(self->at(index));
}

//  QList<QGeoSatelliteInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGeoSatelliteInfo(QList<QGeoSatelliteInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QGeoSatelliteInfo::Attribute, qreal>:
//      QHash<QGeoSatelliteInfo::Attribute, qreal>()
extern "C" Q_DECL_EXPORT
QHash<QGeoSatelliteInfo::Attribute, qreal> *ritual_map_make_QHash_QGeoSatelliteInfo__Attribute_qreal() {
  return new QHash<QGeoSatelliteInfo::Attribute, qreal>();
}

//  QHash<QGeoSatelliteInfo::Attribute, qreal>: insert(const Key &key, const
//      T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QGeoSatelliteInfo__Attribute_qreal(
    QHash<QGeoSatelliteInfo::Attribute, qreal> *self,
    QGeoSatelliteInfo::Attribute key,
    qreal value) {
  self->insert(key, value);
}

//  QHash<QGeoSatelliteInfo::Attribute, qreal>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QGeoSatelliteInfo__Attribute_qreal(
    const QHash<QGeoSatelliteInfo::Attribute, qreal> *self) {
  return self->size();
}

//  QHash<QGeoSatelliteInfo::Attribute, qreal>: the key at a place
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo::Attribute ritual_map_key_QHash_QGeoSatelliteInfo__Attribute_qreal(
    const QHash<QGeoSatelliteInfo::Attribute, qreal> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QGeoSatelliteInfo::Attribute, qreal>: the value at a place
extern "C" Q_DECL_EXPORT
qreal ritual_map_value_QHash_QGeoSatelliteInfo__Attribute_qreal(
    const QHash<QGeoSatelliteInfo::Attribute, qreal> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QGeoSatelliteInfo::Attribute, qreal>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QGeoSatelliteInfo__Attribute_qreal(
    const QHash<QGeoSatelliteInfo::Attribute, qreal> *self,
    QGeoSatelliteInfo::Attribute key) {
  return self->contains(key);
}

//  QHash<QGeoSatelliteInfo::Attribute, qreal>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
qreal ritual_map_get_QHash_QGeoSatelliteInfo__Attribute_qreal(
    const QHash<QGeoSatelliteInfo::Attribute, qreal> *self,
    QGeoSatelliteInfo::Attribute key) {
  return self->value(key);
}

//  QHash<QGeoSatelliteInfo::Attribute, qreal>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QGeoSatelliteInfo__Attribute_qreal(
    QHash<QGeoSatelliteInfo::Attribute, qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoSatelliteInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoSatelliteInfo() {
  return new QMetaType(QMetaType::fromType<QGeoSatelliteInfo>());
}

//  the meta-object moc wrote for QGeoSatelliteInfo, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGeoSatelliteInfo() {
  return &QGeoSatelliteInfo::staticMetaObject;
}

//  the QMetaType of QList<QGeoSatelliteInfo>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QGeoSatelliteInfo() {
  return new QMetaType(QMetaType::fromType<QList<QGeoSatelliteInfo>>());
}

//  the QMetaSequence of QList<QGeoSatelliteInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QGeoSatelliteInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QGeoSatelliteInfo>>());
}

//  the QMetaType of QHash<QGeoSatelliteInfo::Attribute, qreal>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QGeoSatelliteInfo__Attribute_qreal() {
  return new QMetaType(QMetaType::fromType<QHash<QGeoSatelliteInfo::Attribute, qreal>>());
}

//  the QMetaAssociation of QHash<QGeoSatelliteInfo::Attribute, qreal>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QGeoSatelliteInfo__Attribute_qreal() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QGeoSatelliteInfo::Attribute, qreal>>());
}
