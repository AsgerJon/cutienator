//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrview_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DXr/private/qtquick3dxrglobal_p.h>
#include <QtQuick3DXr/QtQuick3DXr>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DXr/private/qquick3dxrview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DXrView::TouchState::~TouchState()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuick3DXrView10TouchStateD1Ev(
    QQuick3DXrView::TouchState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qelapsedtimer.h>

//  QQuick3DXrView::TouchState::TouchState()
extern "C" Q_DECL_EXPORT
QQuick3DXrView::TouchState *ritual_ZN14QQuick3DXrView10TouchStateC1Ev() {
  return new QQuick3DXrView::TouchState();
}

//  QQuick3DXrView::TouchState::TouchState(const QQuick3DXrView::TouchState
//      &other)
extern "C" Q_DECL_EXPORT
QQuick3DXrView::TouchState *ritual_ZN14QQuick3DXrView10TouchStateC1ERKS0_(
    const QQuick3DXrView::TouchState *other) {
  return new QQuick3DXrView::TouchState(*other);
}

//  reads the data member int QQuick3DXrView::TouchState::pointId
extern "C" Q_DECL_EXPORT
int ritual_get_14QQuick3DXrView10TouchState7pointId(
    QQuick3DXrView::TouchState *self) {
  return self->pointId;
}

//  writes the data member int QQuick3DXrView::TouchState::pointId
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState7pointId(
    QQuick3DXrView::TouchState *self,
    int value) {
  self->pointId = value;
}

//  reads the data member bool QQuick3DXrView::TouchState::grabbed
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQuick3DXrView10TouchState7grabbed(
    QQuick3DXrView::TouchState *self) {
  return self->grabbed;
}

//  writes the data member bool QQuick3DXrView::TouchState::grabbed
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState7grabbed(
    QQuick3DXrView::TouchState *self,
    bool value) {
  self->grabbed = value;
}

//  reads the data member bool QQuick3DXrView::TouchState::pressed
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQuick3DXrView10TouchState7pressed(
    QQuick3DXrView::TouchState *self) {
  return self->pressed;
}

//  writes the data member bool QQuick3DXrView::TouchState::pressed
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState7pressed(
    QQuick3DXrView::TouchState *self,
    bool value) {
  self->pressed = value;
}

//  reads the data member qreal QQuick3DXrView::TouchState::touchDistance
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuick3DXrView10TouchState13touchDistance(
    QQuick3DXrView::TouchState *self) {
  return self->touchDistance;
}

//  writes the data member qreal QQuick3DXrView::TouchState::touchDistance
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState13touchDistance(
    QQuick3DXrView::TouchState *self,
    qreal value) {
  self->touchDistance = value;
}

//  reads the data member qreal QQuick3DXrView::TouchState::touchDepth
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuick3DXrView10TouchState10touchDepth(
    QQuick3DXrView::TouchState *self) {
  return self->touchDepth;
}

//  writes the data member qreal QQuick3DXrView::TouchState::touchDepth
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState10touchDepth(
    QQuick3DXrView::TouchState *self,
    qreal value) {
  self->touchDepth = value;
}

//  reads the data member QPointF QQuick3DXrView::TouchState::cursorPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_14QQuick3DXrView10TouchState9cursorPos(
    QQuick3DXrView::TouchState *self) {
  return &self->cursorPos;
}

//  writes the data member QPointF QQuick3DXrView::TouchState::cursorPos
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState9cursorPos(
    QQuick3DXrView::TouchState *self,
    const QPointF *value) {
  self->cursorPos = *value;
}

//  reads the data member QVector3D QQuick3DXrView::TouchState::previous
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14QQuick3DXrView10TouchState8previous(
    QQuick3DXrView::TouchState *self) {
  return &self->previous;
}

//  writes the data member QVector3D QQuick3DXrView::TouchState::previous
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState8previous(
    QQuick3DXrView::TouchState *self,
    const QVector3D *value) {
  self->previous = *value;
}

//  reads the data member QElapsedTimer QQuick3DXrView::TouchState::timer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_14QQuick3DXrView10TouchState5timer(
    QQuick3DXrView::TouchState *self) {
  return &self->timer;
}

//  writes the data member QElapsedTimer QQuick3DXrView::TouchState::timer
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState5timer(
    QQuick3DXrView::TouchState *self,
    const QElapsedTimer *value) {
  self->timer = *value;
}

//  reads the data member QVector3D QQuick3DXrView::TouchState::surfacePoint
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14QQuick3DXrView10TouchState12surfacePoint(
    QQuick3DXrView::TouchState *self) {
  return &self->surfacePoint;
}

//  writes the data member QVector3D QQuick3DXrView::TouchState::surfacePoint
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState12surfacePoint(
    QQuick3DXrView::TouchState *self,
    const QVector3D *value) {
  self->surfacePoint = *value;
}

//  reads the data member QVector3D QQuick3DXrView::TouchState::normal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_14QQuick3DXrView10TouchState6normal(
    QQuick3DXrView::TouchState *self) {
  return &self->normal;
}

//  writes the data member QVector3D QQuick3DXrView::TouchState::normal
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState6normal(
    QQuick3DXrView::TouchState *self,
    const QVector3D *value) {
  self->normal = *value;
}

//  reads the data member QVector2D QQuick3DXrView::TouchState::uvPosition
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_14QQuick3DXrView10TouchState10uvPosition(
    QQuick3DXrView::TouchState *self) {
  return &self->uvPosition;
}

//  writes the data member QVector2D QQuick3DXrView::TouchState::uvPosition
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuick3DXrView10TouchState10uvPosition(
    QQuick3DXrView::TouchState *self,
    const QVector2D *value) {
  self->uvPosition = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DXrView::TouchState, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DXrView_TouchState() {
  return new QMetaType(QMetaType::fromType<QQuick3DXrView::TouchState>());
}
