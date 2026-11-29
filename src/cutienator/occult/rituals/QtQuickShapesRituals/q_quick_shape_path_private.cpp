//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h>
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickShapePath *QQuickShapePathPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_ZN22QQuickShapePathPrivate6q_funcEv(
    QQuickShapePathPrivate *self) {
  return self->q_func();
}

//  const QQuickShapePath *QQuickShapePathPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickShapePath *ritual_ZNK22QQuickShapePathPrivate6q_funcEv(
    const QQuickShapePathPrivate *self) {
  return self->q_func();
}

//  QQuickShapePathPrivate::QQuickShapePathPrivate()
extern "C" Q_DECL_EXPORT
QQuickShapePathPrivate *ritual_ZN22QQuickShapePathPrivateC1Ev() {
  return new QQuickShapePathPrivate();
}

//  void QQuickShapePathPrivate::_q_fillGradientChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickShapePathPrivate22_q_fillGradientChangedEv(
    QQuickShapePathPrivate *self) {
  self->_q_fillGradientChanged();
}

//  void QQuickShapePathPrivate::_q_strokeGradientChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickShapePathPrivate24_q_strokeGradientChangedEv(
    QQuickShapePathPrivate *self) {
  self->_q_strokeGradientChanged();
}

//  void QQuickShapePathPrivate::_q_fillItemDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickShapePathPrivate20_q_fillItemDestroyedEv(
    QQuickShapePathPrivate *self) {
  self->_q_fillItemDestroyed();
}

//  void QQuickShapePathPrivate::writeToDebugStream(QDebug &debug) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QQuickShapePathPrivate18writeToDebugStreamER6QDebug(
    const QQuickShapePathPrivate *self,
    QDebug *debug) {
  self->writeToDebugStream(*debug);
}

//  QQuickShapePathPrivate *QQuickShapePathPrivate::get(QQuickShapePath *p)
extern "C" Q_DECL_EXPORT
QQuickShapePathPrivate *ritual_ZN22QQuickShapePathPrivate3getEP15QQuickShapePath(
    QQuickShapePath *p) {
  return QQuickShapePathPrivate::get(p);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickShapePathPrivate::dirty
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickShapePathPrivate5dirty(QQuickShapePathPrivate *self) {
  return self->dirty;
}

//  writes the data member int QQuickShapePathPrivate::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickShapePathPrivate5dirty(
    QQuickShapePathPrivate *self,
    int value) {
  self->dirty = value;
}

//  reads the data member QQuickShapeStrokeFillParams
//      QQuickShapePathPrivate::sfp
extern "C" Q_DECL_EXPORT
QQuickShapeStrokeFillParams *ritual_get_22QQuickShapePathPrivate3sfp(
    QQuickShapePathPrivate *self) {
  return &self->sfp;
}

//  writes the data member QQuickShapeStrokeFillParams
//      QQuickShapePathPrivate::sfp
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickShapePathPrivate3sfp(
    QQuickShapePathPrivate *self,
    const QQuickShapeStrokeFillParams *value) {
  self->sfp = *value;
}

//  reads the data member QQuickShapePath::PathHints
//      QQuickShapePathPrivate::pathHints
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickShapePathPrivate9pathHints(
    QQuickShapePathPrivate *self) {
  return static_cast<int>(self->pathHints.toInt());
}

//  writes the data member QQuickShapePath::PathHints
//      QQuickShapePathPrivate::pathHints
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickShapePathPrivate9pathHints(
    QQuickShapePathPrivate *self,
    int value) {
  self->pathHints = QFlags<QQuickShapePath::PathHint>::fromInt(value);
}
