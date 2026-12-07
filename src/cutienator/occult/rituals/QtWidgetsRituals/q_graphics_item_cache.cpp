//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/private/qgraphicsscene_p.h>
#include <QtWidgets/qgraphicssceneevent.h>
#include <QtWidgets/qgraphicsview.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtWidgets/qgraphicsproxywidget.h>
#include <QtWidgets/private/qgraphicsscenebsptreeindex_p.h>
#include <QtCore/qbitarray.h>
#include <QtCore/qpoint.h>
#include <QtCore/qstack.h>
#include <QtCore/qvariant.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qnumeric.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qpixmapcache.h>
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qevent.h>
#include <QtGui/qinputmethod.h>
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/qgraphicseffect.h>
#endif
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/private/qgraphicswidget_p.h>
#include <QtWidgets/private/qwidgettextcontrol_p.h>
#include <QtGui/private/qtextdocumentlayout_p.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtWidgets/private/qwidget_p.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtWidgets/private/qgesturemanager_p.h>
#include <QtCore/private/qdebug_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/graphicsview/qgraphicsitem.cpp, line 1484, as _ZN18QGraphicsItemCache5purgeEv
inline void QGraphicsItemCache::purge()
{
    QPixmapCache::remove(key);
    key = QPixmapCache::Key();
    const auto &constDeviceData = deviceData; // avoid detach
    for (const auto &data : constDeviceData)
        QPixmapCache::remove(data.key);
    deviceData.clear();
    allExposed = true;
    exposed.clear();
}
//  -----------------------------------------------------------------------

//  QGraphicsItemCache::QGraphicsItemCache()
extern "C" Q_DECL_EXPORT
QGraphicsItemCache *ritual_ZN18QGraphicsItemCacheC1Ev() {
  return new QGraphicsItemCache();
}

//  void QGraphicsItemCache::purge()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGraphicsItemCache5purgeEv(QGraphicsItemCache *self) {
  self->purge();
}

//  QGraphicsItemCache::~QGraphicsItemCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGraphicsItemCacheD1Ev(QGraphicsItemCache *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  QGraphicsItemCache::QGraphicsItemCache(const QGraphicsItemCache &other)
extern "C" Q_DECL_EXPORT
QGraphicsItemCache *ritual_ZN18QGraphicsItemCacheC1ERKS_(
    const QGraphicsItemCache *other) {
  return new QGraphicsItemCache(*other);
}

//  reads the data member QRect QGraphicsItemCache::boundingRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18QGraphicsItemCache12boundingRect(
    QGraphicsItemCache *self) {
  return &self->boundingRect;
}

//  writes the data member QRect QGraphicsItemCache::boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache12boundingRect(
    QGraphicsItemCache *self,
    const QRect *value) {
  self->boundingRect = *value;
}

//  reads the data member QSize QGraphicsItemCache::fixedSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_18QGraphicsItemCache9fixedSize(QGraphicsItemCache *self) {
  return &self->fixedSize;
}

//  writes the data member QSize QGraphicsItemCache::fixedSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache9fixedSize(
    QGraphicsItemCache *self,
    const QSize *value) {
  self->fixedSize = *value;
}

//  reads the data member QPixmapCache::Key QGraphicsItemCache::key
extern "C" Q_DECL_EXPORT
QPixmapCache::Key *ritual_get_18QGraphicsItemCache3key(
    QGraphicsItemCache *self) {
  return &self->key;
}

//  writes the data member QPixmapCache::Key QGraphicsItemCache::key
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache3key(
    QGraphicsItemCache *self,
    const QPixmapCache::Key *value) {
  self->key = *value;
}

//  reads the data member QList<QRectF> QGraphicsItemCache::exposed
extern "C" Q_DECL_EXPORT
QList<QRectF> *ritual_get_18QGraphicsItemCache7exposed(
    QGraphicsItemCache *self) {
  return &self->exposed;
}

//  writes the data member QList<QRectF> QGraphicsItemCache::exposed
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache7exposed(
    QGraphicsItemCache *self,
    const QList<QRectF> *value) {
  self->exposed = *value;
}

//  reads the data member bool QGraphicsItemCache::allExposed
extern "C" Q_DECL_EXPORT
bool ritual_get_18QGraphicsItemCache10allExposed(QGraphicsItemCache *self) {
  return self->allExposed;
}

//  writes the data member bool QGraphicsItemCache::allExposed
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache10allExposed(
    QGraphicsItemCache *self,
    bool value) {
  self->allExposed = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsItemCache, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsItemCache() {
  return new QMetaType(QMetaType::fromType<QGraphicsItemCache>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
