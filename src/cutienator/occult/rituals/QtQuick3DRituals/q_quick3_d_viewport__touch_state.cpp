//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dviewport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dviewport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QQuick3DViewport::TouchState::TouchState()
extern "C" Q_DECL_EXPORT
QQuick3DViewport::TouchState *ritual_ZN16QQuick3DViewport10TouchStateC1Ev() {
  return new QQuick3DViewport::TouchState();
}

//  reads the data member QQuickItem * QQuick3DViewport::TouchState::target
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_16QQuick3DViewport10TouchState6target(
    QQuick3DViewport::TouchState *self) {
  return self->target;
}

//  writes the data member QQuickItem * QQuick3DViewport::TouchState::target
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DViewport10TouchState6target(
    QQuick3DViewport::TouchState *self,
    QQuickItem *value) {
  self->target = value;
}

//  reads the data member QPointF QQuick3DViewport::TouchState::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16QQuick3DViewport10TouchState8position(
    QQuick3DViewport::TouchState *self) {
  return &self->position;
}

//  writes the data member QPointF QQuick3DViewport::TouchState::position
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DViewport10TouchState8position(
    QQuick3DViewport::TouchState *self,
    const QPointF *value) {
  self->position = *value;
}

//  reads the data member bool QQuick3DViewport::TouchState::isPressed
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuick3DViewport10TouchState9isPressed(
    QQuick3DViewport::TouchState *self) {
  return self->isPressed;
}

//  writes the data member bool QQuick3DViewport::TouchState::isPressed
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuick3DViewport10TouchState9isPressed(
    QQuick3DViewport::TouchState *self,
    bool value) {
  self->isPressed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuick3DViewport::TouchState::~TouchState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuick3DViewport10TouchStateD1Ev(
    QQuick3DViewport::TouchState *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DViewport::TouchState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DViewport_TouchState() {
  return new QMetaType(QMetaType::fromType<QQuick3DViewport::TouchState>());
}
