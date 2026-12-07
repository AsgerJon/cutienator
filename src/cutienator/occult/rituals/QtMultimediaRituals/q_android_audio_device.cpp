//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qandroidaudiodevice_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if defined(Q_OS_ANDROID)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qandroidaudiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qaudioformat.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qandroidaudiodevice_p.h>
#include <QtMultimedia/private/qaudioformat_p.h>
#include <QtMultimedia/private/qaudiodevice_p.h>
#include <QtCore/qjniobject.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevice.cpp, line 36, as _ZN19QAndroidAudioDeviceC1E10QByteArray7QStringN12QAudioDevice4ModeE12QAudioFormatbb
inline QAndroidAudioDevice::QAndroidAudioDevice(QByteArray device, QString desc, QAudioDevice::Mode mode,
                                         QAudioFormat format, bool isBluetoothDevice,
                                         bool isDefaultDevice)
    : QAudioDevicePrivate{ std::move(device), mode, std::move(desc), isDefaultDevice,
                           createAndroidAudioDeviceFormatFromPreferred(format) },
      m_isBluetoothDevice(isBluetoothDevice)
{
}

//  from ../qtmultimedia/src/multimedia/android/qandroidaudiodevice.cpp, line 45, as _ZNK19QAndroidAudioDevice17isBluetoothDeviceEv
inline bool QAndroidAudioDevice::isBluetoothDevice() const
{
    return m_isBluetoothDevice;
}
//  -----------------------------------------------------------------------

//  QAndroidAudioDevice::QAndroidAudioDevice(QByteArray device, QString desc,
//      QAudioDevice::Mode mode, QAudioFormat preferredFormat, bool
//      isBluetoothDevice, bool isDefaultDevice)
extern "C" Q_DECL_EXPORT
QAndroidAudioDevice *ritual_ZN19QAndroidAudioDeviceC1E10QByteArray7QStringN12QAudioDevice4ModeE12QAudioFormatbb(
    const QByteArray *device,
    const QString *desc,
    QAudioDevice::Mode mode,
    const QAudioFormat *preferredFormat,
    bool isBluetoothDevice,
    bool isDefaultDevice) {
  return new QAndroidAudioDevice(
      *device,
      *desc,
      mode,
      *preferredFormat,
      isBluetoothDevice,
      isDefaultDevice);
}

//  bool QAndroidAudioDevice::isBluetoothDevice() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QAndroidAudioDevice17isBluetoothDeviceEv(
    const QAndroidAudioDevice *self) {
  return self->isBluetoothDevice();
}

//  QAndroidAudioDevice::~QAndroidAudioDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAndroidAudioDeviceD1Ev(QAndroidAudioDevice *self) {
  delete self;
}

#endif  // defined(Q_OS_ANDROID)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_ANDROID)

//  QAndroidAudioDevice::QAndroidAudioDevice(const QAndroidAudioDevice
//      &other)
extern "C" Q_DECL_EXPORT
QAndroidAudioDevice *ritual_ZN19QAndroidAudioDeviceC1ERKS_(
    const QAndroidAudioDevice *other) {
  return new QAndroidAudioDevice(*other);
}

//  reads the data member bool QAndroidAudioDevice::m_isBluetoothDevice
extern "C" Q_DECL_EXPORT
bool ritual_get_19QAndroidAudioDevice19m_isBluetoothDevice(
    QAndroidAudioDevice *self) {
  return self->m_isBluetoothDevice;
}

//  writes the data member bool QAndroidAudioDevice::m_isBluetoothDevice
extern "C" Q_DECL_EXPORT
void ritual_set_19QAndroidAudioDevice19m_isBluetoothDevice(
    QAndroidAudioDevice *self,
    bool value) {
  self->m_isBluetoothDevice = value;
}

#endif  // defined(Q_OS_ANDROID)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_ANDROID)

//  the QMetaType of QAndroidAudioDevice, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAndroidAudioDevice() {
  return new QMetaType(QMetaType::fromType<QAndroidAudioDevice>());
}

#endif  // defined(Q_OS_ANDROID)
