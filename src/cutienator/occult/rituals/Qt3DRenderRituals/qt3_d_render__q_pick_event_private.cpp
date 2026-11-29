//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qpickevent_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/qpickevent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QPickEventPrivate::QPickEventPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickEventPrivate *ritual_ZN10Qt3DRender17QPickEventPrivateC1Ev() {
  return new Qt3DRender::QPickEventPrivate();
}

//  QPickEventPrivate *Qt3DRender::QPickEventPrivate::get(QPickEvent *object)
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickEventPrivate *ritual_ZN10Qt3DRender17QPickEventPrivate3getEPNS_10QPickEventE(
    Qt3DRender::QPickEvent *object) {
  return Qt3DRender::QPickEventPrivate::get(object);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtGui/qvectornd.h>
#include <Qt3DCore/qnodeid.h>

//  reads the data member bool Qt3DRender::QPickEventPrivate::m_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender17QPickEventPrivate10m_accepted(
    Qt3DRender::QPickEventPrivate *self) {
  return self->m_accepted;
}

//  writes the data member bool Qt3DRender::QPickEventPrivate::m_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate10m_accepted(
    Qt3DRender::QPickEventPrivate *self,
    bool value) {
  self->m_accepted = value;
}

//  reads the data member QPointF Qt3DRender::QPickEventPrivate::m_position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_10Qt3DRender17QPickEventPrivate10m_position(
    Qt3DRender::QPickEventPrivate *self) {
  return &self->m_position;
}

//  writes the data member QPointF Qt3DRender::QPickEventPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate10m_position(
    Qt3DRender::QPickEventPrivate *self,
    const QPointF *value) {
  self->m_position = *value;
}

//  reads the data member QVector3D
//      Qt3DRender::QPickEventPrivate::m_worldIntersection
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender17QPickEventPrivate19m_worldIntersection(
    Qt3DRender::QPickEventPrivate *self) {
  return &self->m_worldIntersection;
}

//  writes the data member QVector3D
//      Qt3DRender::QPickEventPrivate::m_worldIntersection
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate19m_worldIntersection(
    Qt3DRender::QPickEventPrivate *self,
    const QVector3D *value) {
  self->m_worldIntersection = *value;
}

//  reads the data member QVector3D
//      Qt3DRender::QPickEventPrivate::m_localIntersection
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DRender17QPickEventPrivate19m_localIntersection(
    Qt3DRender::QPickEventPrivate *self) {
  return &self->m_localIntersection;
}

//  writes the data member QVector3D
//      Qt3DRender::QPickEventPrivate::m_localIntersection
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate19m_localIntersection(
    Qt3DRender::QPickEventPrivate *self,
    const QVector3D *value) {
  self->m_localIntersection = *value;
}

//  reads the data member float Qt3DRender::QPickEventPrivate::m_distance
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DRender17QPickEventPrivate10m_distance(
    Qt3DRender::QPickEventPrivate *self) {
  return self->m_distance;
}

//  writes the data member float Qt3DRender::QPickEventPrivate::m_distance
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate10m_distance(
    Qt3DRender::QPickEventPrivate *self,
    float value) {
  self->m_distance = value;
}

//  reads the data member QPickEvent::Buttons
//      Qt3DRender::QPickEventPrivate::m_button
extern "C" Q_DECL_EXPORT
Qt3DRender::QPickEvent::Buttons ritual_get_10Qt3DRender17QPickEventPrivate8m_button(
    Qt3DRender::QPickEventPrivate *self) {
  return self->m_button;
}

//  writes the data member QPickEvent::Buttons
//      Qt3DRender::QPickEventPrivate::m_button
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate8m_button(
    Qt3DRender::QPickEventPrivate *self,
    Qt3DRender::QPickEvent::Buttons value) {
  self->m_button = value;
}

//  reads the data member int Qt3DRender::QPickEventPrivate::m_buttons
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender17QPickEventPrivate9m_buttons(
    Qt3DRender::QPickEventPrivate *self) {
  return self->m_buttons;
}

//  writes the data member int Qt3DRender::QPickEventPrivate::m_buttons
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate9m_buttons(
    Qt3DRender::QPickEventPrivate *self,
    int value) {
  self->m_buttons = value;
}

//  reads the data member int Qt3DRender::QPickEventPrivate::m_modifiers
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender17QPickEventPrivate11m_modifiers(
    Qt3DRender::QPickEventPrivate *self) {
  return self->m_modifiers;
}

//  writes the data member int Qt3DRender::QPickEventPrivate::m_modifiers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate11m_modifiers(
    Qt3DRender::QPickEventPrivate *self,
    int value) {
  self->m_modifiers = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::QPickEventPrivate::m_entity
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender17QPickEventPrivate8m_entity(
    Qt3DRender::QPickEventPrivate *self) {
  return &self->m_entity;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::QPickEventPrivate::m_entity
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate8m_entity(
    Qt3DRender::QPickEventPrivate *self,
    const Qt3DCore::QNodeId *value) {
  self->m_entity = *value;
}

//  reads the data member Qt3DCore::QEntity *
//      Qt3DRender::QPickEventPrivate::m_entityPtr
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_get_10Qt3DRender17QPickEventPrivate11m_entityPtr(
    Qt3DRender::QPickEventPrivate *self) {
  return self->m_entityPtr;
}

//  writes the data member Qt3DCore::QEntity *
//      Qt3DRender::QPickEventPrivate::m_entityPtr
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate11m_entityPtr(
    Qt3DRender::QPickEventPrivate *self,
    Qt3DCore::QEntity *value) {
  self->m_entityPtr = value;
}

//  reads the data member QViewport *
//      Qt3DRender::QPickEventPrivate::m_viewport
extern "C" Q_DECL_EXPORT
Qt3DRender::QViewport *ritual_get_10Qt3DRender17QPickEventPrivate10m_viewport(
    Qt3DRender::QPickEventPrivate *self) {
  return self->m_viewport;
}

//  writes the data member QViewport *
//      Qt3DRender::QPickEventPrivate::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QPickEventPrivate10m_viewport(
    Qt3DRender::QPickEventPrivate *self,
    Qt3DRender::QViewport *value) {
  self->m_viewport = value;
}
