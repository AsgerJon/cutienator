//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qaudiodevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qaudiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(const AudioDeviceFormat &lhs, const AudioDeviceFormat
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN19QAudioDevicePrivate17AudioDeviceFormatES2_(
    const QAudioDevicePrivate::AudioDeviceFormat *lhs,
    const QAudioDevicePrivate::AudioDeviceFormat *rhs) {
  return operator==(*lhs, *rhs);
}

//  QAudioDevicePrivate::AudioDeviceFormat::~AudioDeviceFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAudioDevicePrivate17AudioDeviceFormatD1Ev(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qlist.h>

//  QAudioDevicePrivate::AudioDeviceFormat::AudioDeviceFormat()
extern "C" Q_DECL_EXPORT
QAudioDevicePrivate::AudioDeviceFormat *ritual_ZN19QAudioDevicePrivate17AudioDeviceFormatC1Ev() {
  return new QAudioDevicePrivate::AudioDeviceFormat();
}

//  QAudioDevicePrivate::AudioDeviceFormat::AudioDeviceFormat(const
//      QAudioDevicePrivate::AudioDeviceFormat &other)
extern "C" Q_DECL_EXPORT
QAudioDevicePrivate::AudioDeviceFormat *ritual_ZN19QAudioDevicePrivate17AudioDeviceFormatC1ERKS0_(
    const QAudioDevicePrivate::AudioDeviceFormat *other) {
  return new QAudioDevicePrivate::AudioDeviceFormat(*other);
}

//  reads the data member QAudioFormat
//      QAudioDevicePrivate::AudioDeviceFormat::preferredFormat
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_get_19QAudioDevicePrivate17AudioDeviceFormat15preferredFormat(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  return &self->preferredFormat;
}

//  writes the data member QAudioFormat
//      QAudioDevicePrivate::AudioDeviceFormat::preferredFormat
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioDevicePrivate17AudioDeviceFormat15preferredFormat(
    QAudioDevicePrivate::AudioDeviceFormat *self,
    const QAudioFormat *value) {
  self->preferredFormat = *value;
}

//  reads the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::minimumSampleRate
extern "C" Q_DECL_EXPORT
int ritual_get_19QAudioDevicePrivate17AudioDeviceFormat17minimumSampleRate(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  return self->minimumSampleRate;
}

//  writes the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::minimumSampleRate
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioDevicePrivate17AudioDeviceFormat17minimumSampleRate(
    QAudioDevicePrivate::AudioDeviceFormat *self,
    int value) {
  self->minimumSampleRate = value;
}

//  reads the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::maximumSampleRate
extern "C" Q_DECL_EXPORT
int ritual_get_19QAudioDevicePrivate17AudioDeviceFormat17maximumSampleRate(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  return self->maximumSampleRate;
}

//  writes the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::maximumSampleRate
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioDevicePrivate17AudioDeviceFormat17maximumSampleRate(
    QAudioDevicePrivate::AudioDeviceFormat *self,
    int value) {
  self->maximumSampleRate = value;
}

//  reads the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::minimumChannelCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QAudioDevicePrivate17AudioDeviceFormat19minimumChannelCount(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  return self->minimumChannelCount;
}

//  writes the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::minimumChannelCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioDevicePrivate17AudioDeviceFormat19minimumChannelCount(
    QAudioDevicePrivate::AudioDeviceFormat *self,
    int value) {
  self->minimumChannelCount = value;
}

//  reads the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::maximumChannelCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QAudioDevicePrivate17AudioDeviceFormat19maximumChannelCount(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  return self->maximumChannelCount;
}

//  writes the data member int
//      QAudioDevicePrivate::AudioDeviceFormat::maximumChannelCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioDevicePrivate17AudioDeviceFormat19maximumChannelCount(
    QAudioDevicePrivate::AudioDeviceFormat *self,
    int value) {
  self->maximumChannelCount = value;
}

//  reads the data member QList<QAudioFormat::SampleFormat>
//      QAudioDevicePrivate::AudioDeviceFormat::supportedSampleFormats
extern "C" Q_DECL_EXPORT
QList<QAudioFormat::SampleFormat> *ritual_get_19QAudioDevicePrivate17AudioDeviceFormat22supportedSampleFormats(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  return &self->supportedSampleFormats;
}

//  writes the data member QList<QAudioFormat::SampleFormat>
//      QAudioDevicePrivate::AudioDeviceFormat::supportedSampleFormats
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioDevicePrivate17AudioDeviceFormat22supportedSampleFormats(
    QAudioDevicePrivate::AudioDeviceFormat *self,
    const QList<QAudioFormat::SampleFormat> *value) {
  self->supportedSampleFormats = *value;
}

//  reads the data member QAudioFormat::ChannelConfig
//      QAudioDevicePrivate::AudioDeviceFormat::channelConfiguration
extern "C" Q_DECL_EXPORT
QAudioFormat::ChannelConfig ritual_get_19QAudioDevicePrivate17AudioDeviceFormat20channelConfiguration(
    QAudioDevicePrivate::AudioDeviceFormat *self) {
  return self->channelConfiguration;
}

//  writes the data member QAudioFormat::ChannelConfig
//      QAudioDevicePrivate::AudioDeviceFormat::channelConfiguration
extern "C" Q_DECL_EXPORT
void ritual_set_19QAudioDevicePrivate17AudioDeviceFormat20channelConfiguration(
    QAudioDevicePrivate::AudioDeviceFormat *self,
    QAudioFormat::ChannelConfig value) {
  self->channelConfiguration = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAudioDevicePrivate::AudioDeviceFormat, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioDevicePrivate_AudioDeviceFormat() {
  return new QMetaType(QMetaType::fromType<QAudioDevicePrivate::AudioDeviceFormat>());
}
