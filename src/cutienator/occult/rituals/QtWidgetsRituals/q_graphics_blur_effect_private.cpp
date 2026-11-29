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

//  QGraphicsBlurEffect *QGraphicsBlurEffectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsBlurEffect *ritual_ZN26QGraphicsBlurEffectPrivate6q_funcEv(
    QGraphicsBlurEffectPrivate *self) {
  return self->q_func();
}

//  const QGraphicsBlurEffect *QGraphicsBlurEffectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsBlurEffect *ritual_ZNK26QGraphicsBlurEffectPrivate6q_funcEv(
    const QGraphicsBlurEffectPrivate *self) {
  return self->q_func();
}

//  QGraphicsBlurEffectPrivate::QGraphicsBlurEffectPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsBlurEffectPrivate *ritual_ZN26QGraphicsBlurEffectPrivateC1Ev() {
  return new QGraphicsBlurEffectPrivate();
}

//  QGraphicsBlurEffectPrivate::~QGraphicsBlurEffectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGraphicsBlurEffectPrivateD1Ev(
    QGraphicsBlurEffectPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)

//  reads the data member QPixmapBlurFilter *
//      QGraphicsBlurEffectPrivate::filter
extern "C" Q_DECL_EXPORT
QPixmapBlurFilter *ritual_get_26QGraphicsBlurEffectPrivate6filter(
    QGraphicsBlurEffectPrivate *self) {
  return self->filter;
}

//  writes the data member QPixmapBlurFilter *
//      QGraphicsBlurEffectPrivate::filter
extern "C" Q_DECL_EXPORT
void ritual_set_26QGraphicsBlurEffectPrivate6filter(
    QGraphicsBlurEffectPrivate *self,
    QPixmapBlurFilter *value) {
  self->filter = value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
