//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcansignaldescription.h, Qt 6.12.0. Changes made here are
//  lost, save the 8 rituals of the map QHash<QString,
//  QCanSignalDescription> (mended), and the 8 rituals of the map
//  QCanSignalDescription::MultiplexSignalValues,
//  ritual_map_make_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange
//  and its 7 neighbours, written by hand on 2026-12-07 and kept by hand;
//  see bin/dev_tooling/by_hand.txt.
#include <QtSerialBus/qcansignaldescription.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>
#include <QtSerialBus/QCanSignalDescription>

//  QCanSignalDescription::QCanSignalDescription()
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_ZN21QCanSignalDescriptionC1Ev() {
  return new QCanSignalDescription();
}

//  QCanSignalDescription::QCanSignalDescription(const QCanSignalDescription
//      &other)
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_ZN21QCanSignalDescriptionC1ERKS_(
    const QCanSignalDescription *other) {
  return new QCanSignalDescription(*other);
}

//  QCanSignalDescription::QCanSignalDescription(QCanSignalDescription
//      &&other)
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_ZN21QCanSignalDescriptionC1EOS_(
    QCanSignalDescription *other) {
  return new QCanSignalDescription(std::move(*other));
}

//  QCanSignalDescription::~QCanSignalDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescriptionD1Ev(QCanSignalDescription *self) {
  delete self;
}

//  QCanSignalDescription &QCanSignalDescription::operator=(const
//      QCanSignalDescription &other)
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_ZN21QCanSignalDescriptionaSERKS_(
    QCanSignalDescription *self,
    const QCanSignalDescription *other) {
  return &(self->operator=(*other));
}

//  QCanSignalDescription
//      &QCanSignalDescription::operator=(QCanSignalDescription &&other)
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_ZN21QCanSignalDescriptionaSEOS_(
    QCanSignalDescription *self,
    QCanSignalDescription *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QCanSignalDescription::swap(QCanSignalDescription &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription4swapERS_(
    QCanSignalDescription *self,
    QCanSignalDescription *other) {
  self->swap(*other);
}

//  bool QCanSignalDescription::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QCanSignalDescription7isValidEv(
    const QCanSignalDescription *self) {
  return self->isValid();
}

//  QString QCanSignalDescription::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QCanSignalDescription4nameEv(
    const QCanSignalDescription *self) {
  return new QString(self->name());
}

//  void QCanSignalDescription::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription7setNameERK7QString(
    QCanSignalDescription *self,
    const QString *name) {
  self->setName(*name);
}

//  QString QCanSignalDescription::physicalUnit() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QCanSignalDescription12physicalUnitEv(
    const QCanSignalDescription *self) {
  return new QString(self->physicalUnit());
}

//  void QCanSignalDescription::setPhysicalUnit(const QString &unit)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription15setPhysicalUnitERK7QString(
    QCanSignalDescription *self,
    const QString *unit) {
  self->setPhysicalUnit(*unit);
}

//  QString QCanSignalDescription::receiver() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QCanSignalDescription8receiverEv(
    const QCanSignalDescription *self) {
  return new QString(self->receiver());
}

//  void QCanSignalDescription::setReceiver(const QString &receiver)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription11setReceiverERK7QString(
    QCanSignalDescription *self,
    const QString *receiver) {
  self->setReceiver(*receiver);
}

//  QString QCanSignalDescription::comment() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QCanSignalDescription7commentEv(
    const QCanSignalDescription *self) {
  return new QString(self->comment());
}

//  void QCanSignalDescription::setComment(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription10setCommentERK7QString(
    QCanSignalDescription *self,
    const QString *text) {
  self->setComment(*text);
}

//  QtCanBus::DataSource QCanSignalDescription::dataSource() const
extern "C" Q_DECL_EXPORT
QtCanBus::DataSource ritual_ZNK21QCanSignalDescription10dataSourceEv(
    const QCanSignalDescription *self) {
  return self->dataSource();
}

//  void QCanSignalDescription::setDataSource(QtCanBus::DataSource source)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription13setDataSourceEN8QtCanBus10DataSourceE(
    QCanSignalDescription *self,
    QtCanBus::DataSource source) {
  self->setDataSource(source);
}

//  QSysInfo::Endian QCanSignalDescription::dataEndian() const
extern "C" Q_DECL_EXPORT
QSysInfo::Endian ritual_ZNK21QCanSignalDescription10dataEndianEv(
    const QCanSignalDescription *self) {
  return self->dataEndian();
}

//  void QCanSignalDescription::setDataEndian(QSysInfo::Endian endian)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription13setDataEndianEN8QSysInfo6EndianE(
    QCanSignalDescription *self,
    QSysInfo::Endian endian) {
  self->setDataEndian(endian);
}

//  QtCanBus::DataFormat QCanSignalDescription::dataFormat() const
extern "C" Q_DECL_EXPORT
QtCanBus::DataFormat ritual_ZNK21QCanSignalDescription10dataFormatEv(
    const QCanSignalDescription *self) {
  return self->dataFormat();
}

//  void QCanSignalDescription::setDataFormat(QtCanBus::DataFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription13setDataFormatEN8QtCanBus10DataFormatE(
    QCanSignalDescription *self,
    QtCanBus::DataFormat format) {
  self->setDataFormat(format);
}

//  quint16 QCanSignalDescription::startBit() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK21QCanSignalDescription8startBitEv(
    const QCanSignalDescription *self) {
  return self->startBit();
}

//  void QCanSignalDescription::setStartBit(quint16 bit)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription11setStartBitEt(
    QCanSignalDescription *self,
    quint16 bit) {
  self->setStartBit(bit);
}

//  quint16 QCanSignalDescription::bitLength() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK21QCanSignalDescription9bitLengthEv(
    const QCanSignalDescription *self) {
  return self->bitLength();
}

//  void QCanSignalDescription::setBitLength(quint16 length)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription12setBitLengthEt(
    QCanSignalDescription *self,
    quint16 length) {
  self->setBitLength(length);
}

//  double QCanSignalDescription::factor() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK21QCanSignalDescription6factorEv(
    const QCanSignalDescription *self) {
  return self->factor();
}

//  void QCanSignalDescription::setFactor(double factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription9setFactorEd(
    QCanSignalDescription *self,
    double factor) {
  self->setFactor(factor);
}

//  double QCanSignalDescription::offset() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK21QCanSignalDescription6offsetEv(
    const QCanSignalDescription *self) {
  return self->offset();
}

//  void QCanSignalDescription::setOffset(double offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription9setOffsetEd(
    QCanSignalDescription *self,
    double offset) {
  self->setOffset(offset);
}

//  double QCanSignalDescription::scaling() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK21QCanSignalDescription7scalingEv(
    const QCanSignalDescription *self) {
  return self->scaling();
}

//  void QCanSignalDescription::setScaling(double scaling)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription10setScalingEd(
    QCanSignalDescription *self,
    double scaling) {
  self->setScaling(scaling);
}

//  double QCanSignalDescription::minimum() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK21QCanSignalDescription7minimumEv(
    const QCanSignalDescription *self) {
  return self->minimum();
}

//  double QCanSignalDescription::maximum() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK21QCanSignalDescription7maximumEv(
    const QCanSignalDescription *self) {
  return self->maximum();
}

//  void QCanSignalDescription::setRange(double minimum, double maximum)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription8setRangeEdd(
    QCanSignalDescription *self,
    double minimum,
    double maximum) {
  self->setRange(minimum, maximum);
}

//  QtCanBus::MultiplexState QCanSignalDescription::multiplexState() const
extern "C" Q_DECL_EXPORT
QtCanBus::MultiplexState ritual_ZNK21QCanSignalDescription14multiplexStateEv(
    const QCanSignalDescription *self) {
  return self->multiplexState();
}

//  void QCanSignalDescription::setMultiplexState(QtCanBus::MultiplexState
//      state)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription17setMultiplexStateEN8QtCanBus14MultiplexStateE(
    QCanSignalDescription *self,
    QtCanBus::MultiplexState state) {
  self->setMultiplexState(state);
}

//  MultiplexSignalValues QCanSignalDescription::multiplexSignals() const
extern "C" Q_DECL_EXPORT
QCanSignalDescription::MultiplexSignalValues *ritual_ZNK21QCanSignalDescription16multiplexSignalsEv(
    const QCanSignalDescription *self) {
  return new QCanSignalDescription::MultiplexSignalValues(
      self->multiplexSignals());
}

//  void QCanSignalDescription::clearMultiplexSignals()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription21clearMultiplexSignalsEv(
    QCanSignalDescription *self) {
  self->clearMultiplexSignals();
}

//  void QCanSignalDescription::setMultiplexSignals(const
//      MultiplexSignalValues &multiplexorSignals)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription19setMultiplexSignalsERK5QHashI7QString5QListINS_19MultiplexValueRangeEEE(
    QCanSignalDescription *self,
    const QCanSignalDescription::MultiplexSignalValues *multiplexorSignals) {
  self->setMultiplexSignals(*multiplexorSignals);
}

//  void QCanSignalDescription::addMultiplexSignal(const QString &name, const
//      MultiplexValues &ranges)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription18addMultiplexSignalERK7QStringRK5QListINS_19MultiplexValueRangeEE(
    QCanSignalDescription *self,
    const QString *name,
    const QCanSignalDescription::MultiplexValues *ranges) {
  self->addMultiplexSignal(*name, *ranges);
}

//  void QCanSignalDescription::addMultiplexSignal(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription18addMultiplexSignalERK7QStringRK8QVariant(
    QCanSignalDescription *self,
    const QString *name,
    const QVariant *value) {
  self->addMultiplexSignal(*name, *value);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const QCanSignalDescription &sig)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK21QCanSignalDescription(
    const QDebug *dbg,
    const QCanSignalDescription *sig) {
  return new QDebug(operator<<(*dbg, *sig));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DEBUG_STREAM)
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QList<QCanSignalDescription>::QList()
extern "C" Q_DECL_EXPORT
QList<QCanSignalDescription> *ritual_list_make_QCanSignalDescription() {
  return new QList<QCanSignalDescription>();
}

//  void QList<QCanSignalDescription>::append(const QCanSignalDescription
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCanSignalDescription(
    QList<QCanSignalDescription> *self,
    const QCanSignalDescription *element) {
  self->append(*element);
}

//  qsizetype QList<QCanSignalDescription>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCanSignalDescription(
    const QList<QCanSignalDescription> *self) {
  return self->size();
}

//  const QCanSignalDescription &QList<QCanSignalDescription>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_list_at_QCanSignalDescription(
    const QList<QCanSignalDescription> *self,
    long long index) {
  return new QCanSignalDescription(self->at(index));
}

//  QList<QCanSignalDescription>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCanSignalDescription(
    QList<QCanSignalDescription> *self) {
  delete self;
}

//  a QCanSignalDescription::MultiplexSignalValues a ritual of
//      QCanSignalDescription gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QCanSignalDescription__QCanSignalDescription_MultiplexSignalValues(
    QCanSignalDescription::MultiplexSignalValues *self) {
  delete self;
}

//  Added by hand on 2026-11-30: the rituals of QHash<QString,
//  QCanSignalDescription>, which the cute class calls (its 'QHash[str,
//  QCanSignalDescription]', the map of Qt's private
//  QCanMessageDescriptionPrivate::messageSignals); written as the generator
//  writes those of other maps. Mended by hand on 2026-12-07: they were
//  written for values of QCanSignalDescription::MultiplexValueRange, while
//  the cute class hands over and takes back QCanSignalDescription.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QString, QCanSignalDescription>: QHash()
extern "C" Q_DECL_EXPORT
QHash<QString, QCanSignalDescription> *
ritual_map_make_QHash_QString_QCanSignalDescription() {
  return new QHash<QString, QCanSignalDescription>();
}

//  QHash<QString, QCanSignalDescription>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QCanSignalDescription(
    QHash<QString, QCanSignalDescription> *self,
    const QString *key,
    const QCanSignalDescription *value) {
  self->insert(*key, *value);
}

//  QHash<QString, QCanSignalDescription>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QCanSignalDescription(
    const QHash<QString, QCanSignalDescription> *self) {
  return self->size();
}

//  QHash<QString, QCanSignalDescription>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QHash_QString_QCanSignalDescription(
    const QHash<QString, QCanSignalDescription> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QCanSignalDescription>: the value at a place
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_map_value_QHash_QString_QCanSignalDescription(
    const QHash<QString, QCanSignalDescription> *self,
    long long index) {
  return new QCanSignalDescription(*std::next(self->constBegin(), index));
}

//  QHash<QString, QCanSignalDescription>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QCanSignalDescription(
    const QHash<QString, QCanSignalDescription> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QCanSignalDescription>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QCanSignalDescription *ritual_map_get_QHash_QString_QCanSignalDescription(
    const QHash<QString, QCanSignalDescription> *self,
    const QString *key) {
  return new QCanSignalDescription(self->value(*key));
}

//  QHash<QString, QCanSignalDescription>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QCanSignalDescription(
    QHash<QString, QCanSignalDescription> *self) {
  delete self;
}

//  Written by hand on 2026-12-07: the rituals of the map
//  QCanSignalDescription::MultiplexSignalValues, Qt's name for
//  QHash<QString, QList<QCanSignalDescription::MultiplexValueRange>>,
//  which the cute class's 'multiplexSignals' gives and
//  'setMultiplexSignals' takes (its 'QHash[str,
//  QList[QCanSignalDescription.MultiplexValueRange]]'). Written as the
//  generator writes those of other maps; a value is a list of Qt, handed
//  over and given back as a copy, as the generator hands a value of a class.

//  MultiplexSignalValues: QHash()
extern "C" Q_DECL_EXPORT
QCanSignalDescription::MultiplexSignalValues *
ritual_map_make_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange() {
  return new QCanSignalDescription::MultiplexSignalValues();
}

//  MultiplexSignalValues: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange(
    QCanSignalDescription::MultiplexSignalValues *self,
    const QString *key,
    const QList<QCanSignalDescription::MultiplexValueRange> *value) {
  self->insert(*key, *value);
}

//  MultiplexSignalValues: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange(
    const QCanSignalDescription::MultiplexSignalValues *self) {
  return self->size();
}

//  MultiplexSignalValues: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange(
    const QCanSignalDescription::MultiplexSignalValues *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  MultiplexSignalValues: the value at a place
extern "C" Q_DECL_EXPORT
QList<QCanSignalDescription::MultiplexValueRange> *
ritual_map_value_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange(
    const QCanSignalDescription::MultiplexSignalValues *self,
    long long index) {
  return new QList<QCanSignalDescription::MultiplexValueRange>(
      *std::next(self->constBegin(), index));
}

//  MultiplexSignalValues: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange(
    const QCanSignalDescription::MultiplexSignalValues *self,
    const QString *key) {
  return self->contains(*key);
}

//  MultiplexSignalValues: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QList<QCanSignalDescription::MultiplexValueRange> *
ritual_map_get_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange(
    const QCanSignalDescription::MultiplexSignalValues *self,
    const QString *key) {
  return new QList<QCanSignalDescription::MultiplexValueRange>(
      self->value(*key));
}

//  MultiplexSignalValues: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange(
    QCanSignalDescription::MultiplexSignalValues *self) {
  delete self;
}

//  the QMetaType of QHash<QString,
//      QList<QCanSignalDescription::MultiplexValueRange>>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *
ritual_map_meta_type_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange() {
  return new QMetaType(QMetaType::fromType<
      QHash<QString, QList<QCanSignalDescription::MultiplexValueRange>>>());
}

//  the QMetaAssociation of QHash<QString,
//      QList<QCanSignalDescription::MultiplexValueRange>>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *
ritual_map_meta_association_QHash_QString_QList_QCanSignalDescription__MultiplexValueRange() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<
      QHash<QString, QList<QCanSignalDescription::MultiplexValueRange>>>());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanSignalDescription, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanSignalDescription() {
  return new QMetaType(QMetaType::fromType<QCanSignalDescription>());
}

//  the QMetaType of QList<QCanSignalDescription>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCanSignalDescription() {
  return new QMetaType(QMetaType::fromType<QList<QCanSignalDescription>>());
}

//  the QMetaSequence of QList<QCanSignalDescription>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCanSignalDescription() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCanSignalDescription>>());
}

//  the QMetaType of QHash<QString, QCanSignalDescription>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QCanSignalDescription() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QCanSignalDescription>>());
}

//  the QMetaAssociation of QHash<QString, QCanSignalDescription>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QCanSignalDescription() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QCanSignalDescription>>());
}
