//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgabstractrenderer_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgabstractrenderer_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qsgabstractrenderer_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGAbstractRenderer *QSGAbstractRendererPrivate::q_func()
extern "C" Q_DECL_EXPORT
QSGAbstractRenderer *ritual_ZN26QSGAbstractRendererPrivate6q_funcEv(
    QSGAbstractRendererPrivate *self) {
  return self->q_func();
}

//  const QSGAbstractRenderer *QSGAbstractRendererPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QSGAbstractRenderer *ritual_ZNK26QSGAbstractRendererPrivate6q_funcEv(
    const QSGAbstractRendererPrivate *self) {
  return self->q_func();
}

//  const QSGAbstractRendererPrivate *QSGAbstractRendererPrivate::get(const
//      QSGAbstractRenderer *q)
extern "C" Q_DECL_EXPORT
const QSGAbstractRendererPrivate *ritual_ZN26QSGAbstractRendererPrivate3getEPK19QSGAbstractRenderer(
    const QSGAbstractRenderer *q) {
  return QSGAbstractRendererPrivate::get(q);
}

//  QSGAbstractRendererPrivate::QSGAbstractRendererPrivate()
extern "C" Q_DECL_EXPORT
QSGAbstractRendererPrivate *ritual_ZN26QSGAbstractRendererPrivateC1Ev() {
  return new QSGAbstractRendererPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtCore/qrect.h>

//  reads the data member QSGRootNode *
//      QSGAbstractRendererPrivate::m_root_node
extern "C" Q_DECL_EXPORT
QSGRootNode *ritual_get_26QSGAbstractRendererPrivate11m_root_node(
    QSGAbstractRendererPrivate *self) {
  return self->m_root_node;
}

//  writes the data member QSGRootNode *
//      QSGAbstractRendererPrivate::m_root_node
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate11m_root_node(
    QSGAbstractRendererPrivate *self,
    QSGRootNode *value) {
  self->m_root_node = value;
}

//  reads the data member QColor QSGAbstractRendererPrivate::m_clear_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_26QSGAbstractRendererPrivate13m_clear_color(
    QSGAbstractRendererPrivate *self) {
  return &self->m_clear_color;
}

//  writes the data member QColor QSGAbstractRendererPrivate::m_clear_color
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate13m_clear_color(
    QSGAbstractRendererPrivate *self,
    const QColor *value) {
  self->m_clear_color = *value;
}

//  reads the data member QRect QSGAbstractRendererPrivate::m_device_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_26QSGAbstractRendererPrivate13m_device_rect(
    QSGAbstractRendererPrivate *self) {
  return &self->m_device_rect;
}

//  writes the data member QRect QSGAbstractRendererPrivate::m_device_rect
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate13m_device_rect(
    QSGAbstractRendererPrivate *self,
    const QRect *value) {
  self->m_device_rect = *value;
}

//  reads the data member QRect QSGAbstractRendererPrivate::m_viewport_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_26QSGAbstractRendererPrivate15m_viewport_rect(
    QSGAbstractRendererPrivate *self) {
  return &self->m_viewport_rect;
}

//  writes the data member QRect QSGAbstractRendererPrivate::m_viewport_rect
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate15m_viewport_rect(
    QSGAbstractRendererPrivate *self,
    const QRect *value) {
  self->m_viewport_rect = *value;
}

//  reads the data member uint QSGAbstractRendererPrivate::m_invertFrontFace
extern "C" Q_DECL_EXPORT
uint ritual_get_26QSGAbstractRendererPrivate17m_invertFrontFace(
    QSGAbstractRendererPrivate *self) {
  return self->m_invertFrontFace;
}

//  writes the data member uint QSGAbstractRendererPrivate::m_invertFrontFace
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGAbstractRendererPrivate17m_invertFrontFace(
    QSGAbstractRendererPrivate *self,
    uint value) {
  self->m_invertFrontFace = value;
}
