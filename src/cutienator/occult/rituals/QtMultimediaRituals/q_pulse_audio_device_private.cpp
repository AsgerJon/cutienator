//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qpulseaudiodevice_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(pulseaudio)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qpulseaudiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPulseAudioDevicePrivate::~QPulseAudioDevicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPulseAudioDevicePrivateD1Ev(
    QPulseAudioDevicePrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(pulseaudio)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(pulseaudio)

//  QPulseAudioDevicePrivate::QPulseAudioDevicePrivate(const
//      QPulseAudioDevicePrivate &other)
extern "C" Q_DECL_EXPORT
QPulseAudioDevicePrivate *ritual_ZN24QPulseAudioDevicePrivateC1ERKS_(
    const QPulseAudioDevicePrivate *other) {
  return new QPulseAudioDevicePrivate(*other);
}

#endif  // QT_CONFIG(pulseaudio)
