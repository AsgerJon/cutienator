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

//  QGraphicsDropShadowEffect *QGraphicsDropShadowEffectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsDropShadowEffect *ritual_ZN32QGraphicsDropShadowEffectPrivate6q_funcEv(
    QGraphicsDropShadowEffectPrivate *self) {
  return self->q_func();
}

//  const QGraphicsDropShadowEffect
//      *QGraphicsDropShadowEffectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsDropShadowEffect *ritual_ZNK32QGraphicsDropShadowEffectPrivate6q_funcEv(
    const QGraphicsDropShadowEffectPrivate *self) {
  return self->q_func();
}

//  QGraphicsDropShadowEffectPrivate::QGraphicsDropShadowEffectPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsDropShadowEffectPrivate *ritual_ZN32QGraphicsDropShadowEffectPrivateC1Ev() {
  return new QGraphicsDropShadowEffectPrivate();
}

//  QGraphicsDropShadowEffectPrivate::~QGraphicsDropShadowEffectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGraphicsDropShadowEffectPrivateD1Ev(
    QGraphicsDropShadowEffectPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  reads the data member QPixmapDropShadowFilter *
//      QGraphicsDropShadowEffectPrivate::filter
extern "C" Q_DECL_EXPORT
QPixmapDropShadowFilter *ritual_get_32QGraphicsDropShadowEffectPrivate6filter(
    QGraphicsDropShadowEffectPrivate *self) {
  return self->filter;
}

//  writes the data member QPixmapDropShadowFilter *
//      QGraphicsDropShadowEffectPrivate::filter
extern "C" Q_DECL_EXPORT
void ritual_set_32QGraphicsDropShadowEffectPrivate6filter(
    QGraphicsDropShadowEffectPrivate *self,
    QPixmapDropShadowFilter *value) {
  self->filter = value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
