//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qtextcodec_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore5Compat/qcore5global.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(textcodec)
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qtextcodec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "qplatformdefs.h"
#include <QtCore5Compat/qtextcodec.h>
#include <QtCore5Compat/private/qtextcodec_p.h>
#include <QtCore/qbytearraymatcher.h>
#include <QtCore/qendian.h>
#include <QtCore/qfile.h>
#include <QtCore/qlist.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtCore5Compat/private/qutfcodec_p.h>
#include <QtCore5Compat/private/qlatincodec_p.h>
#if QT_CONFIG(codecs)
#  include <QtCore5Compat/private/qtsciicodec_p.h>
#  include <QtCore5Compat/private/qisciicodec_p.h>
#endif
#if QT_CONFIG(icu)
#include <QtCore5Compat/private/qicucodec_p.h>
#else
#if QT_CONFIG(iconv)
#  include <QtCore5Compat/private/qiconvcodec_p.h>
#endif
#ifdef Q_OS_WIN
#  include <QtCore5Compat/private/qwindowscodec_p.h>
#endif
#  include <QtCore5Compat/private/qsimplecodec_p.h>
#if QT_CONFIG(big_codecs) && QT_CONFIG(textcodec)
#  ifndef Q_OS_INTEGRITY
#    include <QtCore5Compat/private/qgb18030codec_p.h>
#    include <QtCore5Compat/private/qeucjpcodec_p.h>
#    include <QtCore5Compat/private/qjiscodec_p.h>
#    include <QtCore5Compat/private/qsjiscodec_p.h>
#    include <QtCore5Compat/private/qeuckrcodec_p.h>
#    include <QtCore5Compat/private/qbig5codec_p.h>
#  endif
#endif
#endif
#include <mutex>
#include <stdlib.h>
#include <ctype.h>
#include <locale.h>
#if defined (_XOPEN_UNIX) && !defined(Q_OS_QNX) && !defined(Q_OS_ANDROID)
# include <langinfo.h>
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

//  from ../qt5compat/src/core5/codecs/qtextcodec.cpp, line 85, as _ZN14QTextCodecDataC1Ev
inline QTextCodecData::QTextCodecData()
    : codecForLocale(nullptr)
{
}

//  from ../qt5compat/src/core5/codecs/qtextcodec.cpp, line 90, as _ZN14QTextCodecDataD1Ev
inline QTextCodecData::~QTextCodecData()
{
    codecForLocale.storeRelease(nullptr);
    QList<QTextCodec *> tmp = allCodecs;
    allCodecs.clear();
    codecCache.clear();
    for (QList<QTextCodec *>::const_iterator it = tmp.constBegin(); it != tmp.constEnd(); ++it)
        delete *it;
}
//  -----------------------------------------------------------------------

//  QTextCodecData::QTextCodecData()
extern "C" Q_DECL_EXPORT
QTextCodecData *ritual_ZN14QTextCodecDataC1Ev() {
  return new QTextCodecData();
}

//  QTextCodecData::~QTextCodecData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTextCodecDataD1Ev(QTextCodecData *self) {
  delete self;
}

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(textcodec)

//  QTextCodecData::QTextCodecData(const QTextCodecData &other)
extern "C" Q_DECL_EXPORT
QTextCodecData *ritual_ZN14QTextCodecDataC1ERKS_(
    const QTextCodecData *other) {
  return new QTextCodecData(*other);
}

//  reads the data member QList<QTextCodec *> QTextCodecData::allCodecs
extern "C" Q_DECL_EXPORT
QList<QTextCodec *> *ritual_get_14QTextCodecData9allCodecs(
    QTextCodecData *self) {
  return &self->allCodecs;
}

//  writes the data member QList<QTextCodec *> QTextCodecData::allCodecs
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextCodecData9allCodecs(
    QTextCodecData *self,
    const QList<QTextCodec *> *value) {
  self->allCodecs = *value;
}

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(textcodec)

//  reads the data member QTextCodecCache QTextCodecData::codecCache
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QTextCodec *> *ritual_get_14QTextCodecData10codecCache(
    QTextCodecData *self) {
  return &self->codecCache;
}

//  writes the data member QTextCodecCache QTextCodecData::codecCache
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextCodecData10codecCache(
    QTextCodecData *self,
    const QHash<QByteArray, QTextCodec *> *value) {
  self->codecCache = *value;
}

#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textcodec)

//  the QMetaType of QTextCodecData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextCodecData() {
  return new QMetaType(QMetaType::fromType<QTextCodecData>());
}

#endif  // QT_CONFIG(textcodec)
