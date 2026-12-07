//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcanbusframe.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qcanbusframe.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QCanBusFrame::QCanBusFrame(FrameType type)
extern "C" Q_DECL_EXPORT
QCanBusFrame *ritual_ZN12QCanBusFrameC1ENS_9FrameTypeE(
    QCanBusFrame::FrameType type) {
  return new QCanBusFrame(type);
}

//  QCanBusFrame::QCanBusFrame(QCanBusFrame::FrameId identifier, const
//      QByteArray &data)
extern "C" Q_DECL_EXPORT
QCanBusFrame *ritual_ZN12QCanBusFrameC1EjRK10QByteArray(
    QCanBusFrame::FrameId identifier,
    const QByteArray *data) {
  return new QCanBusFrame(identifier, *data);
}

//  bool QCanBusFrame::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCanBusFrame7isValidEv(const QCanBusFrame *self) {
  return self->isValid();
}

//  FrameType QCanBusFrame::frameType() const
extern "C" Q_DECL_EXPORT
QCanBusFrame::FrameType ritual_ZNK12QCanBusFrame9frameTypeEv(
    const QCanBusFrame *self) {
  return self->frameType();
}

//  void QCanBusFrame::setFrameType(FrameType newFormat)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame12setFrameTypeENS_9FrameTypeE(
    QCanBusFrame *self,
    QCanBusFrame::FrameType newFormat) {
  self->setFrameType(newFormat);
}

//  bool QCanBusFrame::hasExtendedFrameFormat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCanBusFrame22hasExtendedFrameFormatEv(
    const QCanBusFrame *self) {
  return self->hasExtendedFrameFormat();
}

//  void QCanBusFrame::setExtendedFrameFormat(bool isExtended)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame22setExtendedFrameFormatEb(
    QCanBusFrame *self,
    bool isExtended) {
  self->setExtendedFrameFormat(isExtended);
}

//  QCanBusFrame::FrameId QCanBusFrame::frameId() const
extern "C" Q_DECL_EXPORT
QCanBusFrame::FrameId ritual_ZNK12QCanBusFrame7frameIdEv(
    const QCanBusFrame *self) {
  return self->frameId();
}

//  void QCanBusFrame::setFrameId(QCanBusFrame::FrameId newFrameId)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame10setFrameIdEj(
    QCanBusFrame *self,
    QCanBusFrame::FrameId newFrameId) {
  self->setFrameId(newFrameId);
}

//  void QCanBusFrame::setPayload(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame10setPayloadERK10QByteArray(
    QCanBusFrame *self,
    const QByteArray *data) {
  self->setPayload(*data);
}

//  void QCanBusFrame::setTimeStamp(TimeStamp ts)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame12setTimeStampENS_9TimeStampE(
    QCanBusFrame *self,
    const QCanBusFrame::TimeStamp *ts) {
  self->setTimeStamp(*ts);
}

//  QByteArray QCanBusFrame::payload() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QCanBusFrame7payloadEv(const QCanBusFrame *self) {
  return new QByteArray(self->payload());
}

//  TimeStamp QCanBusFrame::timeStamp() const
extern "C" Q_DECL_EXPORT
QCanBusFrame::TimeStamp *ritual_ZNK12QCanBusFrame9timeStampEv(
    const QCanBusFrame *self) {
  return new QCanBusFrame::TimeStamp(self->timeStamp());
}

//  FrameErrors QCanBusFrame::error() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QCanBusFrame5errorEv(const QCanBusFrame *self) {
  return static_cast<int>(self->error().toInt());
}

//  void QCanBusFrame::setError(FrameErrors e)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame8setErrorE6QFlagsINS_10FrameErrorEE(
    QCanBusFrame *self,
    int e) {
  self->setError(QFlags<QCanBusFrame::FrameError>::fromInt(e));
}

//  QString QCanBusFrame::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QCanBusFrame8toStringEv(const QCanBusFrame *self) {
  return new QString(self->toString());
}

//  bool QCanBusFrame::hasFlexibleDataRateFormat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCanBusFrame25hasFlexibleDataRateFormatEv(
    const QCanBusFrame *self) {
  return self->hasFlexibleDataRateFormat();
}

//  void QCanBusFrame::setFlexibleDataRateFormat(bool isFlexibleData)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame25setFlexibleDataRateFormatEb(
    QCanBusFrame *self,
    bool isFlexibleData) {
  self->setFlexibleDataRateFormat(isFlexibleData);
}

//  bool QCanBusFrame::hasBitrateSwitch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCanBusFrame16hasBitrateSwitchEv(const QCanBusFrame *self) {
  return self->hasBitrateSwitch();
}

//  void QCanBusFrame::setBitrateSwitch(bool bitrateSwitch)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame16setBitrateSwitchEb(
    QCanBusFrame *self,
    bool bitrateSwitch) {
  self->setBitrateSwitch(bitrateSwitch);
}

//  bool QCanBusFrame::hasErrorStateIndicator() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCanBusFrame22hasErrorStateIndicatorEv(
    const QCanBusFrame *self) {
  return self->hasErrorStateIndicator();
}

//  void QCanBusFrame::setErrorStateIndicator(bool errorStateIndicator)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame22setErrorStateIndicatorEb(
    QCanBusFrame *self,
    bool errorStateIndicator) {
  self->setErrorStateIndicator(errorStateIndicator);
}

//  bool QCanBusFrame::hasLocalEcho() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QCanBusFrame12hasLocalEchoEv(const QCanBusFrame *self) {
  return self->hasLocalEcho();
}

//  void QCanBusFrame::setLocalEcho(bool localEcho)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrame12setLocalEchoEb(
    QCanBusFrame *self,
    bool localEcho) {
  self->setLocalEcho(localEcho);
}

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &a0, const QCanBusFrame &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK12QCanBusFrame(
    QDataStream *a0,
    const QCanBusFrame *a1) {
  return &(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &a0, QCanBusFrame &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR12QCanBusFrame(
    QDataStream *a0,
    QCanBusFrame *a1) {
  return &(operator>>(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QCanBusFrame::~QCanBusFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QCanBusFrameD1Ev(QCanBusFrame *self) {
  delete self;
}

//  QList<QCanBusFrame>::QList()
extern "C" Q_DECL_EXPORT
QList<QCanBusFrame> *ritual_list_make_QCanBusFrame() {
  return new QList<QCanBusFrame>();
}

//  void QList<QCanBusFrame>::append(const QCanBusFrame &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCanBusFrame(
    QList<QCanBusFrame> *self,
    const QCanBusFrame *element) {
  self->append(*element);
}

//  qsizetype QList<QCanBusFrame>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCanBusFrame(const QList<QCanBusFrame> *self) {
  return self->size();
}

//  const QCanBusFrame &QList<QCanBusFrame>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCanBusFrame *ritual_list_at_QCanBusFrame(
    const QList<QCanBusFrame> *self,
    long long index) {
  return new QCanBusFrame(self->at(index));
}

//  QList<QCanBusFrame>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCanBusFrame(QList<QCanBusFrame> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCanBusFrame::QCanBusFrame(const QCanBusFrame &other)
extern "C" Q_DECL_EXPORT
QCanBusFrame *ritual_ZN12QCanBusFrameC1ERKS_(const QCanBusFrame *other) {
  return new QCanBusFrame(*other);
}

//  reads the data member quint32 QCanBusFrame::canId
extern "C" Q_DECL_EXPORT
quint32 ritual_get_12QCanBusFrame5canId(QCanBusFrame *self) {
  return self->canId;
}

//  writes the data member quint32 QCanBusFrame::canId
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame5canId(QCanBusFrame *self, quint32 value) {
  self->canId = value;
}

//  reads the data member quint8 QCanBusFrame::format
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame6format(QCanBusFrame *self) {
  return self->format;
}

//  writes the data member quint8 QCanBusFrame::format
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame6format(QCanBusFrame *self, quint8 value) {
  self->format = value;
}

//  reads the data member quint8 QCanBusFrame::isExtendedFrame
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame15isExtendedFrame(QCanBusFrame *self) {
  return self->isExtendedFrame;
}

//  writes the data member quint8 QCanBusFrame::isExtendedFrame
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame15isExtendedFrame(
    QCanBusFrame *self,
    quint8 value) {
  self->isExtendedFrame = value;
}

//  reads the data member quint8 QCanBusFrame::version
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame7version(QCanBusFrame *self) {
  return self->version;
}

//  writes the data member quint8 QCanBusFrame::version
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame7version(QCanBusFrame *self, quint8 value) {
  self->version = value;
}

//  reads the data member quint8 QCanBusFrame::isValidFrameId
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame14isValidFrameId(QCanBusFrame *self) {
  return self->isValidFrameId;
}

//  writes the data member quint8 QCanBusFrame::isValidFrameId
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame14isValidFrameId(
    QCanBusFrame *self,
    quint8 value) {
  self->isValidFrameId = value;
}

//  reads the data member quint8 QCanBusFrame::isFlexibleDataRate
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame18isFlexibleDataRate(QCanBusFrame *self) {
  return self->isFlexibleDataRate;
}

//  writes the data member quint8 QCanBusFrame::isFlexibleDataRate
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame18isFlexibleDataRate(
    QCanBusFrame *self,
    quint8 value) {
  self->isFlexibleDataRate = value;
}

//  reads the data member quint8 QCanBusFrame::isBitrateSwitch
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame15isBitrateSwitch(QCanBusFrame *self) {
  return self->isBitrateSwitch;
}

//  writes the data member quint8 QCanBusFrame::isBitrateSwitch
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame15isBitrateSwitch(
    QCanBusFrame *self,
    quint8 value) {
  self->isBitrateSwitch = value;
}

//  reads the data member quint8 QCanBusFrame::isErrorStateIndicator
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame21isErrorStateIndicator(QCanBusFrame *self) {
  return self->isErrorStateIndicator;
}

//  writes the data member quint8 QCanBusFrame::isErrorStateIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame21isErrorStateIndicator(
    QCanBusFrame *self,
    quint8 value) {
  self->isErrorStateIndicator = value;
}

//  reads the data member quint8 QCanBusFrame::isLocalEcho
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame11isLocalEcho(QCanBusFrame *self) {
  return self->isLocalEcho;
}

//  writes the data member quint8 QCanBusFrame::isLocalEcho
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame11isLocalEcho(
    QCanBusFrame *self,
    quint8 value) {
  self->isLocalEcho = value;
}

//  reads the data member quint8 QCanBusFrame::reserved0
extern "C" Q_DECL_EXPORT
quint8 ritual_get_12QCanBusFrame9reserved0(QCanBusFrame *self) {
  return self->reserved0;
}

//  writes the data member quint8 QCanBusFrame::reserved0
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame9reserved0(QCanBusFrame *self, quint8 value) {
  self->reserved0 = value;
}

//  reads the data member QByteArray QCanBusFrame::load
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_12QCanBusFrame4load(QCanBusFrame *self) {
  return &self->load;
}

//  writes the data member QByteArray QCanBusFrame::load
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame4load(
    QCanBusFrame *self,
    const QByteArray *value) {
  self->load = *value;
}

//  reads the data member TimeStamp QCanBusFrame::stamp
extern "C" Q_DECL_EXPORT
QCanBusFrame::TimeStamp *ritual_get_12QCanBusFrame5stamp(
    QCanBusFrame *self) {
  return &self->stamp;
}

//  writes the data member TimeStamp QCanBusFrame::stamp
extern "C" Q_DECL_EXPORT
void ritual_set_12QCanBusFrame5stamp(
    QCanBusFrame *self,
    const QCanBusFrame::TimeStamp *value) {
  self->stamp = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanBusFrame, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanBusFrame() {
  return new QMetaType(QMetaType::fromType<QCanBusFrame>());
}

//  the meta-object moc wrote for QCanBusFrame, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCanBusFrame() {
  return &QCanBusFrame::staticMetaObject;
}

//  the QMetaType of QList<QCanBusFrame>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCanBusFrame() {
  return new QMetaType(QMetaType::fromType<QList<QCanBusFrame>>());
}

//  the QMetaSequence of QList<QCanBusFrame>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCanBusFrame() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCanBusFrame>>());
}
