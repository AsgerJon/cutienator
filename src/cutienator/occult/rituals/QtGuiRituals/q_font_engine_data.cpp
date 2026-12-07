//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qfont.h>
#include <QtCore/qdebug.h>
#include <QtGui/qpaintdevice.h>
#include <QtGui/qfontdatabase.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qfontinfo.h>
#include <QtGui/qpainter.h>
#include <QtCore/qhash.h>
#include <QtCore/qdatastream.h>
#include <QtGui/qguiapplication.h>
#include <QtCore/qstringlist.h>
#include <QtGui/qscreen.h>
#include <QtCore/qthread.h>
#include <QtCore/qthreadstorage.h>
#include <QtGui/private/qfont_p.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qpainter_p.h>
#include <QtGui/private/qtextengine_p.h>
#include <limits.h>
#include <QtGui/qpa/qplatformscreen.h>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtGui/qpa/qplatformfontdatabase.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/QMutexLocker>
#include <QtCore/QMutex>
#include <algorithm>
#include <array>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/text/qfont.cpp, line 400, as _ZN15QFontEngineDataC1Ev
inline QFontEngineData::QFontEngineData()
    : ref(0), fontCacheId(QFontCache::instance()->id())
{
    memset(engines, 0, QFontDatabasePrivate::ScriptCount * sizeof(QFontEngine *));
}

//  from src/gui/text/qfont.cpp, line 406, as _ZN15QFontEngineDataD1Ev
inline QFontEngineData::~QFontEngineData()
{
    Q_ASSERT(ref.loadRelaxed() == 0);
    for (int i = 0; i < QFontDatabasePrivate::ScriptCount; ++i) {
        if (engines[i]) {
            if (!engines[i]->ref.deref())
                delete engines[i];
            engines[i] = nullptr;
        }
    }
}
//  -----------------------------------------------------------------------

//  QFontEngineData::QFontEngineData()
extern "C" Q_DECL_EXPORT
QFontEngineData *ritual_ZN15QFontEngineDataC1Ev() {
  return new QFontEngineData();
}

//  QFontEngineData::~QFontEngineData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QFontEngineDataD1Ev(QFontEngineData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QFontEngineData::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_15QFontEngineData3ref(QFontEngineData *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QFontEngineData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_15QFontEngineData3ref(
    QFontEngineData *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member const int QFontEngineData::fontCacheId
extern "C" Q_DECL_EXPORT
int ritual_get_15QFontEngineData11fontCacheId(QFontEngineData *self) {
  return self->fontCacheId;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngineData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngineData() {
  return new QMetaType(QMetaType::fromType<QFontEngineData>());
}
