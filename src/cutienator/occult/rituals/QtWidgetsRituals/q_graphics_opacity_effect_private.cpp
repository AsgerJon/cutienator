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

//  QGraphicsOpacityEffect *QGraphicsOpacityEffectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QGraphicsOpacityEffect *ritual_ZN29QGraphicsOpacityEffectPrivate6q_funcEv(
    QGraphicsOpacityEffectPrivate *self) {
  return self->q_func();
}

//  const QGraphicsOpacityEffect *QGraphicsOpacityEffectPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QGraphicsOpacityEffect *ritual_ZNK29QGraphicsOpacityEffectPrivate6q_funcEv(
    const QGraphicsOpacityEffectPrivate *self) {
  return self->q_func();
}

//  QGraphicsOpacityEffectPrivate::QGraphicsOpacityEffectPrivate()
extern "C" Q_DECL_EXPORT
QGraphicsOpacityEffectPrivate *ritual_ZN29QGraphicsOpacityEffectPrivateC1Ev() {
  return new QGraphicsOpacityEffectPrivate();
}

//  QGraphicsOpacityEffectPrivate::~QGraphicsOpacityEffectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGraphicsOpacityEffectPrivateD1Ev(
    QGraphicsOpacityEffectPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicseffect)
#if QT_CONFIG(graphicseffect)
#include <QtGui/qbrush.h>

//  reads the data member qreal QGraphicsOpacityEffectPrivate::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QGraphicsOpacityEffectPrivate7opacity(
    QGraphicsOpacityEffectPrivate *self) {
  return self->opacity;
}

//  writes the data member qreal QGraphicsOpacityEffectPrivate::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate7opacity(
    QGraphicsOpacityEffectPrivate *self,
    qreal value) {
  self->opacity = value;
}

//  reads the data member QBrush QGraphicsOpacityEffectPrivate::opacityMask
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_29QGraphicsOpacityEffectPrivate11opacityMask(
    QGraphicsOpacityEffectPrivate *self) {
  return &self->opacityMask;
}

//  writes the data member QBrush QGraphicsOpacityEffectPrivate::opacityMask
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate11opacityMask(
    QGraphicsOpacityEffectPrivate *self,
    const QBrush *value) {
  self->opacityMask = *value;
}

//  reads the data member uint
//      QGraphicsOpacityEffectPrivate::isFullyTransparent
extern "C" Q_DECL_EXPORT
uint ritual_get_29QGraphicsOpacityEffectPrivate18isFullyTransparent(
    QGraphicsOpacityEffectPrivate *self) {
  return self->isFullyTransparent;
}

//  writes the data member uint
//      QGraphicsOpacityEffectPrivate::isFullyTransparent
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate18isFullyTransparent(
    QGraphicsOpacityEffectPrivate *self,
    uint value) {
  self->isFullyTransparent = value;
}

//  reads the data member uint QGraphicsOpacityEffectPrivate::isFullyOpaque
extern "C" Q_DECL_EXPORT
uint ritual_get_29QGraphicsOpacityEffectPrivate13isFullyOpaque(
    QGraphicsOpacityEffectPrivate *self) {
  return self->isFullyOpaque;
}

//  writes the data member uint QGraphicsOpacityEffectPrivate::isFullyOpaque
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate13isFullyOpaque(
    QGraphicsOpacityEffectPrivate *self,
    uint value) {
  self->isFullyOpaque = value;
}

//  reads the data member uint QGraphicsOpacityEffectPrivate::hasOpacityMask
extern "C" Q_DECL_EXPORT
uint ritual_get_29QGraphicsOpacityEffectPrivate14hasOpacityMask(
    QGraphicsOpacityEffectPrivate *self) {
  return self->hasOpacityMask;
}

//  writes the data member uint QGraphicsOpacityEffectPrivate::hasOpacityMask
extern "C" Q_DECL_EXPORT
void ritual_set_29QGraphicsOpacityEffectPrivate14hasOpacityMask(
    QGraphicsOpacityEffectPrivate *self,
    uint value) {
  self->hasOpacityMask = value;
}

#endif  // QT_CONFIG(graphicseffect)
#endif  // QT_CONFIG(graphicseffect)
