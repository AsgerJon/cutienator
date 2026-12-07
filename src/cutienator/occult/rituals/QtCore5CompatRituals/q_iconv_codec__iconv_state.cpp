//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qiconvcodec_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore5Compat/qcore5global.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(iconv) && QT_CONFIG(textcodec) && !QT_CONFIG(icu)
#if QT_CONFIG(iconv)
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qiconvcodec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/private/qiconvcodec_p.h>
#include <QtCore5Compat/private/qtextcodec_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qthreadstorage.h>
#include <errno.h>
#include <locale.h>
#include <stdio.h>
#include <dlfcn.h>
#include <unistd.h>
#if defined(_XOPEN_UNIX) && !defined(Q_OS_QNX)
#  include <langinfo.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt5compat/src/core5/codecs/qiconvcodec.cpp, line 63, as _ZN11QIconvCodec10IconvStateC1EPv
inline QIconvCodec::IconvState::IconvState(iconv_t x)
    : buffer(array), bufferLen(sizeof array), cd(x)
{
}

//  from ../qt5compat/src/core5/codecs/qiconvcodec.cpp, line 68, as _ZN11QIconvCodec10IconvStateD1Ev
inline QIconvCodec::IconvState::~IconvState()
{
    if (cd != reinterpret_cast<iconv_t>(-1))
        iconv_close(cd);
    if (buffer != array)
        delete[] buffer;
}

//  from ../qt5compat/src/core5/codecs/qiconvcodec.cpp, line 76, as _ZN11QIconvCodec10IconvState9saveCharsEPKci
inline void QIconvCodec::IconvState::saveChars(const char *c, int count)
{
    if (count > bufferLen) {
        if (buffer != array)
            delete[] buffer;
        buffer = new char[bufferLen = count];
    }

    memcpy(buffer, c, count);
}
//  -----------------------------------------------------------------------

//  QIconvCodec::IconvState::IconvState(iconv_t x)
extern "C" Q_DECL_EXPORT
QIconvCodec::IconvState *ritual_ZN11QIconvCodec10IconvStateC1EPv(iconv_t x) {
  return new QIconvCodec::IconvState(x);
}

//  QIconvCodec::IconvState::~IconvState()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconvCodec10IconvStateD1Ev(QIconvCodec::IconvState *self) {
  delete self;
}

//  void QIconvCodec::IconvState::saveChars(const char *c, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconvCodec10IconvState9saveCharsEPKci(
    QIconvCodec::IconvState *self,
    const char *c,
    int count) {
  self->saveChars(c, count);
}

#endif  // QT_CONFIG(iconv)
#endif  // QT_CONFIG(iconv) && QT_CONFIG(textcodec) && !QT_CONFIG(icu)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(iconv) && QT_CONFIG(textcodec) && !QT_CONFIG(icu)
#if QT_CONFIG(iconv)

//  reads the data member char * QIconvCodec::IconvState::buffer
extern "C" Q_DECL_EXPORT
char *ritual_get_11QIconvCodec10IconvState6buffer(
    QIconvCodec::IconvState *self) {
  return self->buffer;
}

//  writes the data member char * QIconvCodec::IconvState::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconvCodec10IconvState6buffer(
    QIconvCodec::IconvState *self,
    char *value) {
  self->buffer = value;
}

//  reads the data member int QIconvCodec::IconvState::bufferLen
extern "C" Q_DECL_EXPORT
int ritual_get_11QIconvCodec10IconvState9bufferLen(
    QIconvCodec::IconvState *self) {
  return self->bufferLen;
}

//  writes the data member int QIconvCodec::IconvState::bufferLen
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconvCodec10IconvState9bufferLen(
    QIconvCodec::IconvState *self,
    int value) {
  self->bufferLen = value;
}

//  reads the data member iconv_t QIconvCodec::IconvState::cd
extern "C" Q_DECL_EXPORT
iconv_t ritual_get_11QIconvCodec10IconvState2cd(
    QIconvCodec::IconvState *self) {
  return self->cd;
}

//  writes the data member iconv_t QIconvCodec::IconvState::cd
extern "C" Q_DECL_EXPORT
void ritual_set_11QIconvCodec10IconvState2cd(
    QIconvCodec::IconvState *self,
    iconv_t value) {
  self->cd = value;
}

#endif  // QT_CONFIG(iconv)
#endif  // QT_CONFIG(iconv) && QT_CONFIG(textcodec) && !QT_CONFIG(icu)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(iconv) && QT_CONFIG(textcodec) && !QT_CONFIG(icu)
#if QT_CONFIG(iconv)

//  the QMetaType of QIconvCodec::IconvState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIconvCodec_IconvState() {
  return new QMetaType(QMetaType::fromType<QIconvCodec::IconvState>());
}

#endif  // QT_CONFIG(iconv)
#endif  // QT_CONFIG(iconv) && QT_CONFIG(textcodec) && !QT_CONFIG(icu)
