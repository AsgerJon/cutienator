//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qmediaformat.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtMultimedia/qmediaformat.h>
#if QT_CONFIG(mimetype)
#include <QtCore/qmimetype.h>
#endif
#include <QtCore/qstring.h>
#include <QtCore/QList>
#include <QtMultimedia/QMediaFormat>

//  QMediaFormat::QMediaFormat(FileFormat format)
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_ZN12QMediaFormatC1ENS_10FileFormatE(
    QMediaFormat::FileFormat format) {
  return new QMediaFormat(format);
}

//  QMediaFormat::~QMediaFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMediaFormatD1Ev(QMediaFormat *self) {
  delete self;
}

//  QMediaFormat::QMediaFormat(const QMediaFormat &other)
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_ZN12QMediaFormatC1ERKS_(const QMediaFormat *other) {
  return new QMediaFormat(*other);
}

//  QMediaFormat &QMediaFormat::operator=(const QMediaFormat &other)
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_ZN12QMediaFormataSERKS_(
    QMediaFormat *self,
    const QMediaFormat *other) {
  return &(self->operator=(*other));
}

//  QMediaFormat::QMediaFormat(QMediaFormat &&other)
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_ZN12QMediaFormatC1EOS_(QMediaFormat *other) {
  return new QMediaFormat(std::move(*other));
}

//  QMediaFormat &QMediaFormat::operator=(QMediaFormat &&other)
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_ZN12QMediaFormataSEOS_(
    QMediaFormat *self,
    QMediaFormat *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QMediaFormat::swap(QMediaFormat &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMediaFormat4swapERS_(
    QMediaFormat *self,
    QMediaFormat *other) {
  self->swap(*other);
}

//  FileFormat QMediaFormat::fileFormat() const
extern "C" Q_DECL_EXPORT
QMediaFormat::FileFormat ritual_ZNK12QMediaFormat10fileFormatEv(
    const QMediaFormat *self) {
  return self->fileFormat();
}

//  void QMediaFormat::setFileFormat(FileFormat f)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMediaFormat13setFileFormatENS_10FileFormatE(
    QMediaFormat *self,
    QMediaFormat::FileFormat f) {
  self->setFileFormat(f);
}

//  void QMediaFormat::setVideoCodec(VideoCodec codec)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMediaFormat13setVideoCodecENS_10VideoCodecE(
    QMediaFormat *self,
    QMediaFormat::VideoCodec codec) {
  self->setVideoCodec(codec);
}

//  VideoCodec QMediaFormat::videoCodec() const
extern "C" Q_DECL_EXPORT
QMediaFormat::VideoCodec ritual_ZNK12QMediaFormat10videoCodecEv(
    const QMediaFormat *self) {
  return self->videoCodec();
}

//  void QMediaFormat::setAudioCodec(AudioCodec codec)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMediaFormat13setAudioCodecENS_10AudioCodecE(
    QMediaFormat *self,
    QMediaFormat::AudioCodec codec) {
  self->setAudioCodec(codec);
}

//  AudioCodec QMediaFormat::audioCodec() const
extern "C" Q_DECL_EXPORT
QMediaFormat::AudioCodec ritual_ZNK12QMediaFormat10audioCodecEv(
    const QMediaFormat *self) {
  return self->audioCodec();
}

//  bool QMediaFormat::isSupported(ConversionMode mode) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QMediaFormat11isSupportedENS_14ConversionModeE(
    const QMediaFormat *self,
    QMediaFormat::ConversionMode mode) {
  return self->isSupported(mode);
}

#if QT_CONFIG(mimetype)
//  QMimeType QMediaFormat::mimeType() const
extern "C" Q_DECL_EXPORT
QMimeType *ritual_ZNK12QMediaFormat8mimeTypeEv(const QMediaFormat *self) {
  return new QMimeType(self->mimeType());
}
#endif  // QT_CONFIG(mimetype)

//  QList<FileFormat> QMediaFormat::supportedFileFormats(ConversionMode m)
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::FileFormat> *ritual_ZN12QMediaFormat20supportedFileFormatsENS_14ConversionModeE(
    QMediaFormat *self,
    QMediaFormat::ConversionMode m) {
  return new QList<QMediaFormat::FileFormat>(self->supportedFileFormats(m));
}

//  QList<VideoCodec> QMediaFormat::supportedVideoCodecs(ConversionMode m)
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::VideoCodec> *ritual_ZN12QMediaFormat20supportedVideoCodecsENS_14ConversionModeE(
    QMediaFormat *self,
    QMediaFormat::ConversionMode m) {
  return new QList<QMediaFormat::VideoCodec>(self->supportedVideoCodecs(m));
}

//  QList<AudioCodec> QMediaFormat::supportedAudioCodecs(ConversionMode m)
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::AudioCodec> *ritual_ZN12QMediaFormat20supportedAudioCodecsENS_14ConversionModeE(
    QMediaFormat *self,
    QMediaFormat::ConversionMode m) {
  return new QList<QMediaFormat::AudioCodec>(self->supportedAudioCodecs(m));
}

//  QString QMediaFormat::fileFormatName(FileFormat fileFormat)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QMediaFormat14fileFormatNameENS_10FileFormatE(
    QMediaFormat::FileFormat fileFormat) {
  return new QString(QMediaFormat::fileFormatName(fileFormat));
}

//  QString QMediaFormat::audioCodecName(AudioCodec codec)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QMediaFormat14audioCodecNameENS_10AudioCodecE(
    QMediaFormat::AudioCodec codec) {
  return new QString(QMediaFormat::audioCodecName(codec));
}

//  QString QMediaFormat::videoCodecName(VideoCodec codec)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QMediaFormat14videoCodecNameENS_10VideoCodecE(
    QMediaFormat::VideoCodec codec) {
  return new QString(QMediaFormat::videoCodecName(codec));
}

//  QString QMediaFormat::fileFormatDescription(QMediaFormat::FileFormat
//      fileFormat)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QMediaFormat21fileFormatDescriptionENS_10FileFormatE(
    QMediaFormat::FileFormat fileFormat) {
  return new QString(QMediaFormat::fileFormatDescription(fileFormat));
}

//  QString QMediaFormat::audioCodecDescription(QMediaFormat::AudioCodec
//      codec)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QMediaFormat21audioCodecDescriptionENS_10AudioCodecE(
    QMediaFormat::AudioCodec codec) {
  return new QString(QMediaFormat::audioCodecDescription(codec));
}

//  QString QMediaFormat::videoCodecDescription(QMediaFormat::VideoCodec
//      codec)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QMediaFormat21videoCodecDescriptionENS_10VideoCodecE(
    QMediaFormat::VideoCodec codec) {
  return new QString(QMediaFormat::videoCodecDescription(codec));
}

//  bool QMediaFormat::operator==(const QMediaFormat &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QMediaFormateqERKS_(
    const QMediaFormat *self,
    const QMediaFormat *other) {
  return self->operator==(*other);
}

//  bool QMediaFormat::operator!=(const QMediaFormat &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QMediaFormatneERKS_(
    const QMediaFormat *self,
    const QMediaFormat *other) {
  return self->operator!=(*other);
}

//  void QMediaFormat::resolveForEncoding(ResolveFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QMediaFormat18resolveForEncodingENS_12ResolveFlagsE(
    QMediaFormat *self,
    QMediaFormat::ResolveFlags flags) {
  self->resolveForEncoding(flags);
}

//  a QList<QMediaFormat::FileFormat> a ritual of QMediaFormat gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMediaFormat__QList_QMediaFormat_FileFormat(
    QList<QMediaFormat::FileFormat> *self) {
  delete self;
}

//  a QList<QMediaFormat::VideoCodec> a ritual of QMediaFormat gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMediaFormat__QList_QMediaFormat_VideoCodec(
    QList<QMediaFormat::VideoCodec> *self) {
  delete self;
}

//  a QList<QMediaFormat::AudioCodec> a ritual of QMediaFormat gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMediaFormat__QList_QMediaFormat_AudioCodec(
    QList<QMediaFormat::AudioCodec> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member FileFormat QMediaFormat::fmt
extern "C" Q_DECL_EXPORT
QMediaFormat::FileFormat ritual_get_12QMediaFormat3fmt(QMediaFormat *self) {
  return self->fmt;
}

//  writes the data member FileFormat QMediaFormat::fmt
extern "C" Q_DECL_EXPORT
void ritual_set_12QMediaFormat3fmt(
    QMediaFormat *self,
    QMediaFormat::FileFormat value) {
  self->fmt = value;
}

//  reads the data member AudioCodec QMediaFormat::audio
extern "C" Q_DECL_EXPORT
QMediaFormat::AudioCodec ritual_get_12QMediaFormat5audio(
    QMediaFormat *self) {
  return self->audio;
}

//  writes the data member AudioCodec QMediaFormat::audio
extern "C" Q_DECL_EXPORT
void ritual_set_12QMediaFormat5audio(
    QMediaFormat *self,
    QMediaFormat::AudioCodec value) {
  self->audio = value;
}

//  reads the data member VideoCodec QMediaFormat::video
extern "C" Q_DECL_EXPORT
QMediaFormat::VideoCodec ritual_get_12QMediaFormat5video(
    QMediaFormat *self) {
  return self->video;
}

//  writes the data member VideoCodec QMediaFormat::video
extern "C" Q_DECL_EXPORT
void ritual_set_12QMediaFormat5video(
    QMediaFormat *self,
    QMediaFormat::VideoCodec value) {
  self->video = value;
}

//  QList<QMediaFormat::FileFormat>::QList()
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::FileFormat> *ritual_list_make_QMediaFormat__FileFormat() {
  return new QList<QMediaFormat::FileFormat>();
}

//  void QList<QMediaFormat::FileFormat>::append(const
//      QMediaFormat::FileFormat &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMediaFormat__FileFormat(
    QList<QMediaFormat::FileFormat> *self,
    QMediaFormat::FileFormat element) {
  self->append(element);
}

//  qsizetype QList<QMediaFormat::FileFormat>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMediaFormat__FileFormat(
    const QList<QMediaFormat::FileFormat> *self) {
  return self->size();
}

//  const QMediaFormat::FileFormat
//      &QList<QMediaFormat::FileFormat>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMediaFormat::FileFormat ritual_list_at_QMediaFormat__FileFormat(
    const QList<QMediaFormat::FileFormat> *self,
    long long index) {
  return self->at(index);
}

//  QList<QMediaFormat::FileFormat>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMediaFormat__FileFormat(
    QList<QMediaFormat::FileFormat> *self) {
  delete self;
}

//  QList<QMediaFormat::VideoCodec>::QList()
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::VideoCodec> *ritual_list_make_QMediaFormat__VideoCodec() {
  return new QList<QMediaFormat::VideoCodec>();
}

//  void QList<QMediaFormat::VideoCodec>::append(const
//      QMediaFormat::VideoCodec &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMediaFormat__VideoCodec(
    QList<QMediaFormat::VideoCodec> *self,
    QMediaFormat::VideoCodec element) {
  self->append(element);
}

//  qsizetype QList<QMediaFormat::VideoCodec>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMediaFormat__VideoCodec(
    const QList<QMediaFormat::VideoCodec> *self) {
  return self->size();
}

//  const QMediaFormat::VideoCodec
//      &QList<QMediaFormat::VideoCodec>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMediaFormat::VideoCodec ritual_list_at_QMediaFormat__VideoCodec(
    const QList<QMediaFormat::VideoCodec> *self,
    long long index) {
  return self->at(index);
}

//  QList<QMediaFormat::VideoCodec>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMediaFormat__VideoCodec(
    QList<QMediaFormat::VideoCodec> *self) {
  delete self;
}

//  QList<QMediaFormat::AudioCodec>::QList()
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::AudioCodec> *ritual_list_make_QMediaFormat__AudioCodec() {
  return new QList<QMediaFormat::AudioCodec>();
}

//  void QList<QMediaFormat::AudioCodec>::append(const
//      QMediaFormat::AudioCodec &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMediaFormat__AudioCodec(
    QList<QMediaFormat::AudioCodec> *self,
    QMediaFormat::AudioCodec element) {
  self->append(element);
}

//  qsizetype QList<QMediaFormat::AudioCodec>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMediaFormat__AudioCodec(
    const QList<QMediaFormat::AudioCodec> *self) {
  return self->size();
}

//  const QMediaFormat::AudioCodec
//      &QList<QMediaFormat::AudioCodec>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMediaFormat::AudioCodec ritual_list_at_QMediaFormat__AudioCodec(
    const QList<QMediaFormat::AudioCodec> *self,
    long long index) {
  return self->at(index);
}

//  QList<QMediaFormat::AudioCodec>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMediaFormat__AudioCodec(
    QList<QMediaFormat::AudioCodec> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMediaFormat, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaFormat() {
  return new QMetaType(QMetaType::fromType<QMediaFormat>());
}

//  the meta-object moc wrote for QMediaFormat, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMediaFormat() {
  return &QMediaFormat::staticMetaObject;
}

//  the QMetaType of QList<QMediaFormat::FileFormat>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMediaFormat__FileFormat() {
  return new QMetaType(QMetaType::fromType<QList<QMediaFormat::FileFormat>>());
}

//  the QMetaSequence of QList<QMediaFormat::FileFormat>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMediaFormat__FileFormat() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMediaFormat::FileFormat>>());
}

//  the QMetaType of QList<QMediaFormat::VideoCodec>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMediaFormat__VideoCodec() {
  return new QMetaType(QMetaType::fromType<QList<QMediaFormat::VideoCodec>>());
}

//  the QMetaSequence of QList<QMediaFormat::VideoCodec>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMediaFormat__VideoCodec() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMediaFormat::VideoCodec>>());
}

//  the QMetaType of QList<QMediaFormat::AudioCodec>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMediaFormat__AudioCodec() {
  return new QMetaType(QMetaType::fromType<QList<QMediaFormat::AudioCodec>>());
}

//  the QMetaSequence of QList<QMediaFormat::AudioCodec>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMediaFormat__AudioCodec() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMediaFormat::AudioCodec>>());
}
