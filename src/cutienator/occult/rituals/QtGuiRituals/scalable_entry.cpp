//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_ICON)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qiconloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtGui/qpixmap.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef QT_NO_ICON
#include <QtGui/private/qiconloader_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qicon_p.h>
#include <QtGui/QIconEnginePlugin>
#include <QtGui/QPixmapCache>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/qfontdatabase.h>
#include <QtGui/QPalette>
#include <QtCore/qmath.h>
#include <QtCore/QList>
#include <QtCore/QDir>
#include <QtCore/qloggingcategory.h>
#if QT_CONFIG(settings)
#include <QtCore/QSettings>
#endif
#include <QtGui/QPainter>
#include <QtGui/private/qhexstring_p.h>
#include <QtCore/private/qfactoryloader_p.h>
#include <QtGui/private/qfonticonengine_p.h>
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

using namespace Qt::StringLiterals;

//  from src/gui/image/qiconloader.cpp, line 970, as _ZN13ScalableEntry6pixmapERK5QSizeN5QIcon4ModeENS3_5StateEd
#if !defined(QT_NO_ICON)
inline QPixmap ScalableEntry::pixmap(const QSize &size, QIcon::Mode mode, QIcon::State state, qreal scale)
{
    if (svgIcon.isNull())
        svgIcon = QIcon(filename);

    return svgIcon.pixmap(size, scale, mode, state);
}
#endif  // !defined(QT_NO_ICON)
//  -----------------------------------------------------------------------

#if !defined(QT_NO_ICON)
//  QPixmap ScalableEntry::pixmap(const QSize &size, QIcon::Mode mode,
//      QIcon::State state, qreal scale)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN13ScalableEntry6pixmapERK5QSizeN5QIcon4ModeENS3_5StateEd(
    ScalableEntry *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state,
    qreal scale) {
  return new QPixmap(self->pixmap(*size, mode, state, scale));
}
#endif  // !defined(QT_NO_ICON)

//  ScalableEntry::~ScalableEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN13ScalableEntryD1Ev(ScalableEntry *self) {
  delete self;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_ICON)
#include <QtGui/qicon.h>

#if !defined(QT_NO_ICON)
//  ScalableEntry::ScalableEntry()
extern "C" Q_DECL_EXPORT
ScalableEntry *ritual_ZN13ScalableEntryC1Ev() {
  return new ScalableEntry();
}
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
//  ScalableEntry::ScalableEntry(const ScalableEntry &other)
extern "C" Q_DECL_EXPORT
ScalableEntry *ritual_ZN13ScalableEntryC1ERKS_(const ScalableEntry *other) {
  return new ScalableEntry(*other);
}
#endif  // !defined(QT_NO_ICON)

//  reads the data member QIcon ScalableEntry::svgIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_13ScalableEntry7svgIcon(ScalableEntry *self) {
  return &self->svgIcon;
}

//  writes the data member QIcon ScalableEntry::svgIcon
extern "C" Q_DECL_EXPORT
void ritual_set_13ScalableEntry7svgIcon(
    ScalableEntry *self,
    const QIcon *value) {
  self->svgIcon = *value;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_ICON)

//  the QMetaType of ScalableEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_ScalableEntry() {
  return new QMetaType(QMetaType::fromType<ScalableEntry>());
}

#endif  // !defined(QT_NO_ICON)
