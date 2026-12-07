//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qaudiodevice.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qaudiodevice.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtMultimedia/QAudioFormat>

//  QAudioDevice::QAudioDevice()
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN12QAudioDeviceC1Ev() {
  return new QAudioDevice();
}

//  QAudioDevice::QAudioDevice(const QAudioDevice &other)
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN12QAudioDeviceC1ERKS_(const QAudioDevice *other) {
  return new QAudioDevice(*other);
}

//  QAudioDevice::~QAudioDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioDeviceD1Ev(QAudioDevice *self) {
  delete self;
}

//  QAudioDevice::QAudioDevice(QAudioDevice &&other)
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN12QAudioDeviceC1EOS_(QAudioDevice *other) {
  return new QAudioDevice(std::move(*other));
}

//  QAudioDevice &QAudioDevice::operator=(QAudioDevice &&other)
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN12QAudioDeviceaSEOS_(
    QAudioDevice *self,
    QAudioDevice *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QAudioDevice::swap(QAudioDevice &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QAudioDevice4swapERS_(
    QAudioDevice *self,
    QAudioDevice *other) {
  self->swap(*other);
}

//  QAudioDevice &QAudioDevice::operator=(const QAudioDevice &other)
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN12QAudioDeviceaSERKS_(
    QAudioDevice *self,
    const QAudioDevice *other) {
  return &(self->operator=(*other));
}

//  bool QAudioDevice::operator==(const QAudioDevice &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QAudioDeviceeqERKS_(
    const QAudioDevice *self,
    const QAudioDevice *other) {
  return self->operator==(*other);
}

//  bool QAudioDevice::operator!=(const QAudioDevice &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QAudioDeviceneERKS_(
    const QAudioDevice *self,
    const QAudioDevice *other) {
  return self->operator!=(*other);
}

//  bool QAudioDevice::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QAudioDevice6isNullEv(const QAudioDevice *self) {
  return self->isNull();
}

//  QByteArray QAudioDevice::id() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK12QAudioDevice2idEv(const QAudioDevice *self) {
  return new QByteArray(self->id());
}

//  QString QAudioDevice::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QAudioDevice11descriptionEv(const QAudioDevice *self) {
  return new QString(self->description());
}

//  bool QAudioDevice::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QAudioDevice9isDefaultEv(const QAudioDevice *self) {
  return self->isDefault();
}

//  QAudioDevice::Mode QAudioDevice::mode() const
extern "C" Q_DECL_EXPORT
QAudioDevice::Mode ritual_ZNK12QAudioDevice4modeEv(
    const QAudioDevice *self) {
  return self->mode();
}

//  bool QAudioDevice::isFormatSupported(const QAudioFormat &format) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QAudioDevice17isFormatSupportedERK12QAudioFormat(
    const QAudioDevice *self,
    const QAudioFormat *format) {
  return self->isFormatSupported(*format);
}

//  QAudioFormat QAudioDevice::preferredFormat() const
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZNK12QAudioDevice15preferredFormatEv(
    const QAudioDevice *self) {
  return new QAudioFormat(self->preferredFormat());
}

//  int QAudioDevice::minimumSampleRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioDevice17minimumSampleRateEv(const QAudioDevice *self) {
  return self->minimumSampleRate();
}

//  int QAudioDevice::maximumSampleRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioDevice17maximumSampleRateEv(const QAudioDevice *self) {
  return self->maximumSampleRate();
}

//  int QAudioDevice::minimumChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioDevice19minimumChannelCountEv(
    const QAudioDevice *self) {
  return self->minimumChannelCount();
}

//  int QAudioDevice::maximumChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QAudioDevice19maximumChannelCountEv(
    const QAudioDevice *self) {
  return self->maximumChannelCount();
}

//  QList<QAudioFormat::SampleFormat> QAudioDevice::supportedSampleFormats()
//      const
extern "C" Q_DECL_EXPORT
QList<QAudioFormat::SampleFormat> *ritual_ZNK12QAudioDevice22supportedSampleFormatsEv(
    const QAudioDevice *self) {
  return new QList<QAudioFormat::SampleFormat>(
      self->supportedSampleFormats());
}

//  QAudioFormat::ChannelConfig QAudioDevice::channelConfiguration() const
extern "C" Q_DECL_EXPORT
QAudioFormat::ChannelConfig ritual_ZNK12QAudioDevice20channelConfigurationEv(
    const QAudioDevice *self) {
  return self->channelConfiguration();
}

#if QT_DEPRECATED_SINCE(6, 10)
//  const QAudioDevicePrivate *QAudioDevice::handle() const
extern "C" Q_DECL_EXPORT
const QAudioDevicePrivate *ritual_ZNK12QAudioDevice6handleEv(
    const QAudioDevice *self) {
  return self->handle();
}
#endif  // QT_DEPRECATED_SINCE(6, 10)

//  QAudioDevice::QAudioDevice(QAudioDevicePrivate *p)
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN12QAudioDeviceC1EP19QAudioDevicePrivate(
    QAudioDevicePrivate *p) {
  return new QAudioDevice(p);
}

//  QList<QAudioDevice>::QList()
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_list_make_QAudioDevice() {
  return new QList<QAudioDevice>();
}

//  void QList<QAudioDevice>::append(const QAudioDevice &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAudioDevice(
    QList<QAudioDevice> *self,
    const QAudioDevice *element) {
  self->append(*element);
}

//  qsizetype QList<QAudioDevice>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAudioDevice(const QList<QAudioDevice> *self) {
  return self->size();
}

//  const QAudioDevice &QList<QAudioDevice>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_list_at_QAudioDevice(
    const QList<QAudioDevice> *self,
    long long index) {
  return new QAudioDevice(self->at(index));
}

//  QList<QAudioDevice>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAudioDevice(QList<QAudioDevice> *self) {
  delete self;
}

//  a QList<QAudioFormat::SampleFormat> a ritual of QAudioDevice gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAudioDevice__QList_QAudioFormat_SampleFormat(
    QList<QAudioFormat::SampleFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAudioDevice, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioDevice() {
  return new QMetaType(QMetaType::fromType<QAudioDevice>());
}

//  the meta-object moc wrote for QAudioDevice, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAudioDevice() {
  return &QAudioDevice::staticMetaObject;
}

//  the QMetaType of QList<QAudioDevice>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAudioDevice() {
  return new QMetaType(QMetaType::fromType<QList<QAudioDevice>>());
}

//  the QMetaSequence of QList<QAudioDevice>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAudioDevice() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAudioDevice>>());
}
