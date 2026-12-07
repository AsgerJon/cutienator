//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrendernode_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrendernode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGRenderNodePrivate::QSGRenderNodePrivate()
extern "C" Q_DECL_EXPORT
QSGRenderNodePrivate *ritual_ZN20QSGRenderNodePrivateC1Ev() {
  return new QSGRenderNodePrivate();
}

//  QSGRenderNodePrivate *QSGRenderNodePrivate::get(QSGRenderNode *node)
extern "C" Q_DECL_EXPORT
QSGRenderNodePrivate *ritual_ZN20QSGRenderNodePrivate3getEP13QSGRenderNode(
    QSGRenderNode *node) {
  return QSGRenderNodePrivate::get(node);
}

//  QSGRenderNodePrivate::~QSGRenderNodePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSGRenderNodePrivateD1Ev(QSGRenderNodePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/private/qsgrenderer_p.h>
#include <QtGui/qmatrix4x4.h>

//  QSGRenderNodePrivate::QSGRenderNodePrivate(const QSGRenderNodePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QSGRenderNodePrivate *ritual_ZN20QSGRenderNodePrivateC1ERKS_(
    const QSGRenderNodePrivate *other) {
  return new QSGRenderNodePrivate(*other);
}

//  reads the data member const QMatrix4x4 * QSGRenderNodePrivate::m_matrix
extern "C" Q_DECL_EXPORT
const QMatrix4x4 *ritual_get_20QSGRenderNodePrivate8m_matrix(
    QSGRenderNodePrivate *self) {
  return self->m_matrix;
}

//  writes the data member const QMatrix4x4 * QSGRenderNodePrivate::m_matrix
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGRenderNodePrivate8m_matrix(
    QSGRenderNodePrivate *self,
    const QMatrix4x4 *value) {
  self->m_matrix = value;
}

//  reads the data member const QSGClipNode *
//      QSGRenderNodePrivate::m_clip_list
extern "C" Q_DECL_EXPORT
const QSGClipNode *ritual_get_20QSGRenderNodePrivate11m_clip_list(
    QSGRenderNodePrivate *self) {
  return self->m_clip_list;
}

//  writes the data member const QSGClipNode *
//      QSGRenderNodePrivate::m_clip_list
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGRenderNodePrivate11m_clip_list(
    QSGRenderNodePrivate *self,
    const QSGClipNode *value) {
  self->m_clip_list = value;
}

//  reads the data member qreal QSGRenderNodePrivate::m_opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QSGRenderNodePrivate9m_opacity(
    QSGRenderNodePrivate *self) {
  return self->m_opacity;
}

//  writes the data member qreal QSGRenderNodePrivate::m_opacity
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGRenderNodePrivate9m_opacity(
    QSGRenderNodePrivate *self,
    qreal value) {
  self->m_opacity = value;
}

//  reads the data member QSGRenderTarget QSGRenderNodePrivate::m_rt
extern "C" Q_DECL_EXPORT
QSGRenderTarget *ritual_get_20QSGRenderNodePrivate4m_rt(
    QSGRenderNodePrivate *self) {
  return &self->m_rt;
}

//  writes the data member QSGRenderTarget QSGRenderNodePrivate::m_rt
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGRenderNodePrivate4m_rt(
    QSGRenderNodePrivate *self,
    const QSGRenderTarget *value) {
  self->m_rt = *value;
}

//  reads the data member QMatrix4x4 QSGRenderNodePrivate::m_localMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_20QSGRenderNodePrivate13m_localMatrix(
    QSGRenderNodePrivate *self) {
  return &self->m_localMatrix;
}

//  writes the data member QMatrix4x4 QSGRenderNodePrivate::m_localMatrix
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGRenderNodePrivate13m_localMatrix(
    QSGRenderNodePrivate *self,
    const QMatrix4x4 *value) {
  self->m_localMatrix = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRenderNodePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRenderNodePrivate() {
  return new QMetaType(QMetaType::fromType<QSGRenderNodePrivate>());
}
