//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qalsaaudiodevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(alsa)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qalsaaudiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>

//  QAlsaAudioDeviceInfo::QAlsaAudioDeviceInfo(const QByteArray &dev, const
//      QString &description, QAudioDevice::Mode mode)
extern "C" Q_DECL_EXPORT
QAlsaAudioDeviceInfo *ritual_ZN20QAlsaAudioDeviceInfoC1ERK10QByteArrayRK7QStringN12QAudioDevice4ModeE(
    const QByteArray *dev,
    const QString *description,
    QAudioDevice::Mode mode) {
  return new QAlsaAudioDeviceInfo(*dev, *description, mode);
}

//  QAlsaAudioDeviceInfo::~QAlsaAudioDeviceInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAlsaAudioDeviceInfoD1Ev(QAlsaAudioDeviceInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(alsa)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(alsa)

//  the QMetaType of QAlsaAudioDeviceInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAlsaAudioDeviceInfo() {
  return new QMetaType(QMetaType::fromType<QAlsaAudioDeviceInfo>());
}

#endif  // QT_CONFIG(alsa)
