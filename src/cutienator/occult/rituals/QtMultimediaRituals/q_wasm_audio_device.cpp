//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qwasmaudiodevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#if defined(Q_OS_WASM)
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qwasmaudiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qwasmaudiodevice_p.h>
#include <emscripten.h>
#include <emscripten/val.h>
#include <emscripten/bind.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/wasm/qwasmaudiodevice.cpp, line 64, as _ZN16QWasmAudioDeviceC1EPKcS1_bN12QAudioDevice4ModeE
inline QWasmAudioDevice::QWasmAudioDevice(const char *device, const char *desc, bool isDef,
                                   QAudioDevice::Mode mode)
    : QAudioDevicePrivate(device, mode, QString::fromUtf8(desc), isDef,
                          createDefaultWasmAudioDeviceFormat())
{
}
//  -----------------------------------------------------------------------

//  QWasmAudioDevice::QWasmAudioDevice(const char *device, const char
//      *description, bool isDefault, QAudioDevice::Mode mode)
extern "C" Q_DECL_EXPORT
QWasmAudioDevice *ritual_ZN16QWasmAudioDeviceC1EPKcS1_bN12QAudioDevice4ModeE(
    const char *device,
    const char *description,
    bool isDefault,
    QAudioDevice::Mode mode) {
  return new QWasmAudioDevice(device, description, isDefault, mode);
}

//  QWasmAudioDevice::~QWasmAudioDevice()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWasmAudioDeviceD1Ev(QWasmAudioDevice *self) {
  delete self;
}

#endif  // defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_WASM)

//  QWasmAudioDevice::QWasmAudioDevice(const QWasmAudioDevice &other)
extern "C" Q_DECL_EXPORT
QWasmAudioDevice *ritual_ZN16QWasmAudioDeviceC1ERKS_(
    const QWasmAudioDevice *other) {
  return new QWasmAudioDevice(*other);
}

#endif  // defined(Q_OS_WASM)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if defined(Q_OS_WASM)

//  the QMetaType of QWasmAudioDevice, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWasmAudioDevice() {
  return new QMetaType(QMetaType::fromType<QWasmAudioDevice>());
}

#endif  // defined(Q_OS_WASM)
