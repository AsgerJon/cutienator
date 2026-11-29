//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qqnxaudiodevice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(qnx_io_audio)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qqnxaudiodevice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qqnxaudiodevice_p.h>
#include <array>
#include <sys/asoundlib.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/qnx/qqnxaudiodevice.cpp, line 74, as _ZN18QnxAudioDeviceInfoD1Ev
inline QnxAudioDeviceInfo::~QnxAudioDeviceInfo()
{
}
//  -----------------------------------------------------------------------

//  QnxAudioDeviceInfo::~QnxAudioDeviceInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QnxAudioDeviceInfoD1Ev(QnxAudioDeviceInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(qnx_io_audio)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qnx_io_audio)

//  QnxAudioDeviceInfo::QnxAudioDeviceInfo(const QnxAudioDeviceInfo &other)
extern "C" Q_DECL_EXPORT
QnxAudioDeviceInfo *ritual_ZN18QnxAudioDeviceInfoC1ERKS_(
    const QnxAudioDeviceInfo *other) {
  return new QnxAudioDeviceInfo(*other);
}

#endif  // QT_CONFIG(qnx_io_audio)
