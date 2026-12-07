//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qaudioformat.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qaudioformat.h>

//  bool QAudioFormat::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QAudioFormat7isValidEv(const QAudioFormat *self) {
  return self->isValid();
}

//  void QAudioFormat::setSampleRate(int sampleRate)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioFormat13setSampleRateEi(
    QAudioFormat *self,
    int sampleRate) {
  self->setSampleRate(sampleRate);
}

//  int QAudioFormat::sampleRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioFormat10sampleRateEv(const QAudioFormat *self) {
  return self->sampleRate();
}

//  void QAudioFormat::setChannelConfig(ChannelConfig config)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioFormat16setChannelConfigENS_13ChannelConfigE(
    QAudioFormat *self,
    QAudioFormat::ChannelConfig config) {
  self->setChannelConfig(config);
}

//  ChannelConfig QAudioFormat::channelConfig() const
extern "C" Q_DECL_EXPORT
QAudioFormat::ChannelConfig ritual_ZNK12QAudioFormat13channelConfigEv(
    const QAudioFormat *self) {
  return self->channelConfig();
}

//  void QAudioFormat::setChannelCount(int channelCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioFormat15setChannelCountEi(
    QAudioFormat *self,
    int channelCount) {
  self->setChannelCount(channelCount);
}

//  int QAudioFormat::channelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioFormat12channelCountEv(const QAudioFormat *self) {
  return self->channelCount();
}

//  int QAudioFormat::channelOffset(AudioChannelPosition channel) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioFormat13channelOffsetENS_20AudioChannelPositionE(
    const QAudioFormat *self,
    QAudioFormat::AudioChannelPosition channel) {
  return self->channelOffset(channel);
}

//  void QAudioFormat::setSampleFormat(SampleFormat f)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioFormat15setSampleFormatENS_12SampleFormatE(
    QAudioFormat *self,
    QAudioFormat::SampleFormat f) {
  self->setSampleFormat(f);
}

//  SampleFormat QAudioFormat::sampleFormat() const
extern "C" Q_DECL_EXPORT
QAudioFormat::SampleFormat ritual_ZNK12QAudioFormat12sampleFormatEv(
    const QAudioFormat *self) {
  return self->sampleFormat();
}

//  qint32 QAudioFormat::bytesForDuration(qint64 microseconds) const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK12QAudioFormat16bytesForDurationEx(
    const QAudioFormat *self,
    qint64 microseconds) {
  return self->bytesForDuration(microseconds);
}

//  qint64 QAudioFormat::durationForBytes(qint32 byteCount) const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QAudioFormat16durationForBytesEi(
    const QAudioFormat *self,
    qint32 byteCount) {
  return self->durationForBytes(byteCount);
}

//  qint32 QAudioFormat::bytesForFrames(qint32 frameCount) const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK12QAudioFormat14bytesForFramesEi(
    const QAudioFormat *self,
    qint32 frameCount) {
  return self->bytesForFrames(frameCount);
}

//  qint32 QAudioFormat::framesForBytes(qint32 byteCount) const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK12QAudioFormat14framesForBytesEi(
    const QAudioFormat *self,
    qint32 byteCount) {
  return self->framesForBytes(byteCount);
}

//  qint32 QAudioFormat::framesForDuration(qint64 microseconds) const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK12QAudioFormat17framesForDurationEx(
    const QAudioFormat *self,
    qint64 microseconds) {
  return self->framesForDuration(microseconds);
}

//  qint64 QAudioFormat::durationForFrames(qint32 frameCount) const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK12QAudioFormat17durationForFramesEi(
    const QAudioFormat *self,
    qint32 frameCount) {
  return self->durationForFrames(frameCount);
}

//  int QAudioFormat::bytesPerFrame() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioFormat13bytesPerFrameEv(const QAudioFormat *self) {
  return self->bytesPerFrame();
}

//  int QAudioFormat::bytesPerSample() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioFormat14bytesPerSampleEv(const QAudioFormat *self) {
  return self->bytesPerSample();
}

//  float QAudioFormat::normalizedSampleValue(const void *sample) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QAudioFormat21normalizedSampleValueEPKv(
    const QAudioFormat *self,
    const void *sample) {
  return self->normalizedSampleValue(sample);
}

//  bool operator==(const QAudioFormat &a, const QAudioFormat &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QAudioFormatS1_(
    const QAudioFormat *a,
    const QAudioFormat *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QAudioFormat &a, const QAudioFormat &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QAudioFormatS1_(
    const QAudioFormat *a,
    const QAudioFormat *b) {
  return operator!=(*a, *b);
}

//  ChannelConfig QAudioFormat::defaultChannelConfigForChannelCount(int
//      channelCount)
extern "C" Q_DECL_EXPORT
QAudioFormat::ChannelConfig ritual_ZN12QAudioFormat35defaultChannelConfigForChannelCountEi(
    int channelCount) {
  return QAudioFormat::defaultChannelConfigForChannelCount(channelCount);
}

//  QAudioFormat::~QAudioFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioFormatD1Ev(QAudioFormat *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QAudioFormat::QAudioFormat()
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZN12QAudioFormatC1Ev() {
  return new QAudioFormat();
}

//  QAudioFormat::QAudioFormat(const QAudioFormat &other)
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZN12QAudioFormatC1ERKS_(const QAudioFormat *other) {
  return new QAudioFormat(*other);
}

//  reads the data member SampleFormat QAudioFormat::m_sampleFormat
extern "C" Q_DECL_EXPORT
QAudioFormat::SampleFormat ritual_get_12QAudioFormat14m_sampleFormat(
    QAudioFormat *self) {
  return self->m_sampleFormat;
}

//  writes the data member SampleFormat QAudioFormat::m_sampleFormat
extern "C" Q_DECL_EXPORT
void ritual_set_12QAudioFormat14m_sampleFormat(
    QAudioFormat *self,
    QAudioFormat::SampleFormat value) {
  self->m_sampleFormat = value;
}

//  reads the data member short QAudioFormat::m_channelCount
extern "C" Q_DECL_EXPORT
short ritual_get_12QAudioFormat14m_channelCount(QAudioFormat *self) {
  return self->m_channelCount;
}

//  writes the data member short QAudioFormat::m_channelCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QAudioFormat14m_channelCount(
    QAudioFormat *self,
    short value) {
  self->m_channelCount = value;
}

//  reads the data member ChannelConfig QAudioFormat::m_channelConfig
extern "C" Q_DECL_EXPORT
QAudioFormat::ChannelConfig ritual_get_12QAudioFormat15m_channelConfig(
    QAudioFormat *self) {
  return self->m_channelConfig;
}

//  writes the data member ChannelConfig QAudioFormat::m_channelConfig
extern "C" Q_DECL_EXPORT
void ritual_set_12QAudioFormat15m_channelConfig(
    QAudioFormat *self,
    QAudioFormat::ChannelConfig value) {
  self->m_channelConfig = value;
}

//  reads the data member int QAudioFormat::m_sampleRate
extern "C" Q_DECL_EXPORT
int ritual_get_12QAudioFormat12m_sampleRate(QAudioFormat *self) {
  return self->m_sampleRate;
}

//  writes the data member int QAudioFormat::m_sampleRate
extern "C" Q_DECL_EXPORT
void ritual_set_12QAudioFormat12m_sampleRate(QAudioFormat *self, int value) {
  self->m_sampleRate = value;
}

//  reads the data member quint64 QAudioFormat::reserved
extern "C" Q_DECL_EXPORT
quint64 ritual_get_12QAudioFormat8reserved(QAudioFormat *self) {
  return self->reserved;
}

//  writes the data member quint64 QAudioFormat::reserved
extern "C" Q_DECL_EXPORT
void ritual_set_12QAudioFormat8reserved(QAudioFormat *self, quint64 value) {
  self->reserved = value;
}

//  QList<QAudioFormat::SampleFormat>::QList()
extern "C" Q_DECL_EXPORT
QList<QAudioFormat::SampleFormat> *ritual_list_make_QAudioFormat__SampleFormat() {
  return new QList<QAudioFormat::SampleFormat>();
}

//  void QList<QAudioFormat::SampleFormat>::append(const
//      QAudioFormat::SampleFormat &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAudioFormat__SampleFormat(
    QList<QAudioFormat::SampleFormat> *self,
    QAudioFormat::SampleFormat element) {
  self->append(element);
}

//  qsizetype QList<QAudioFormat::SampleFormat>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAudioFormat__SampleFormat(
    const QList<QAudioFormat::SampleFormat> *self) {
  return self->size();
}

//  const QAudioFormat::SampleFormat
//      &QList<QAudioFormat::SampleFormat>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAudioFormat::SampleFormat ritual_list_at_QAudioFormat__SampleFormat(
    const QList<QAudioFormat::SampleFormat> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAudioFormat::SampleFormat>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAudioFormat__SampleFormat(
    QList<QAudioFormat::SampleFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAudioFormat, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioFormat() {
  return new QMetaType(QMetaType::fromType<QAudioFormat>());
}

//  the QMetaType of QList<QAudioFormat::SampleFormat>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAudioFormat__SampleFormat() {
  return new QMetaType(QMetaType::fromType<QList<QAudioFormat::SampleFormat>>());
}

//  the QMetaSequence of QList<QAudioFormat::SampleFormat>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAudioFormat__SampleFormat() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAudioFormat::SampleFormat>>());
}
