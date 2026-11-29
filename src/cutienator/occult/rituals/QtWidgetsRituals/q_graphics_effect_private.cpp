//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicseffect_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicseffect)
#include <QtWidgets/qgraphicseffect.h>
#endif
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qgraphicseffect_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicseffect_p.h>
#include <QtWidgets/private/qgraphicsitem_p.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtGui/qimage.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpaintengine.h>
#include <QtCore/qrect.h>
#include <QtCore/qdebug.h>
#include <QtGui/private/qdrawhelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/effects/qgraphicseffect.cpp, line 355, as _ZNK28QGraphicsEffectSourcePrivate15invalidateCacheENS_16InvalidateReasonE
inline void QGraphicsEffectSourcePrivate::invalidateCache(InvalidateReason reason) const
{
    if (m_cachedMode != QGraphicsEffect::PadToEffectiveBoundingRect
        && (reason == EffectRectChanged
            || (reason == TransformChanged && m_cachedSystem == Qt::LogicalCoordinates))) {
        return;
    }

    QPixmapCache::remove(m_cacheKey);
}
//  -----------------------------------------------------------------------

//  QGraphicsEffect *QGraphicsEffectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsEffect *ritual_ZN22QGraphicsEffectPrivate6q_funcEv(
    QGraphicsEffectPrivate *self) {
  return self->q_func();
}

//  const QGraphicsEffect *QGraphicsEffectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsEffect *ritual_ZNK22QGraphicsEffectPrivate6q_funcEv(
    const QGraphicsEffectPrivate *self) {
  return self->q_func();
}

//  QGraphicsEffectPrivate::QGraphicsEffectPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsEffectPrivate *ritual_ZN22QGraphicsEffectPrivateC1Ev() {
  return new QGraphicsEffectPrivate();
}

//  QGraphicsEffectPrivate::~QGraphicsEffectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsEffectPrivateD1Ev(QGraphicsEffectPrivate *self) {
  delete self;
}

//  void
//      QGraphicsEffectPrivate::setGraphicsEffectSource(QGraphicsEffectSource
//      *newSource)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGraphicsEffectPrivate23setGraphicsEffectSourceEP21QGraphicsEffectSource(
    QGraphicsEffectPrivate *self,
    QGraphicsEffectSource *newSource) {
  self->setGraphicsEffectSource(newSource);
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  reads the data member QGraphicsEffectSource *
//      QGraphicsEffectPrivate::source
extern "C" Q_DECL_EXPORT
QGraphicsEffectSource *ritual_get_22QGraphicsEffectPrivate6source(
    QGraphicsEffectPrivate *self) {
  return self->source;
}

//  writes the data member QGraphicsEffectSource *
//      QGraphicsEffectPrivate::source
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsEffectPrivate6source(
    QGraphicsEffectPrivate *self,
    QGraphicsEffectSource *value) {
  self->source = value;
}

//  reads the data member QRectF QGraphicsEffectPrivate::boundingRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QGraphicsEffectPrivate12boundingRect(
    QGraphicsEffectPrivate *self) {
  return &self->boundingRect;
}

//  writes the data member QRectF QGraphicsEffectPrivate::boundingRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsEffectPrivate12boundingRect(
    QGraphicsEffectPrivate *self,
    const QRectF *value) {
  self->boundingRect = *value;
}

//  reads the data member quint32 QGraphicsEffectPrivate::isEnabled
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QGraphicsEffectPrivate9isEnabled(
    QGraphicsEffectPrivate *self) {
  return self->isEnabled;
}

//  writes the data member quint32 QGraphicsEffectPrivate::isEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsEffectPrivate9isEnabled(
    QGraphicsEffectPrivate *self,
    quint32 value) {
  self->isEnabled = value;
}

//  reads the data member quint32 QGraphicsEffectPrivate::padding
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QGraphicsEffectPrivate7padding(
    QGraphicsEffectPrivate *self) {
  return self->padding;
}

//  writes the data member quint32 QGraphicsEffectPrivate::padding
extern "C" Q_DECL_EXPORT
void ritual_set_22QGraphicsEffectPrivate7padding(
    QGraphicsEffectPrivate *self,
    quint32 value) {
  self->padding = value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
