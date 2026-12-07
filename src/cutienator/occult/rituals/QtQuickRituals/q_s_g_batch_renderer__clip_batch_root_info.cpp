//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::ClipBatchRootInfo::~ClipBatchRootInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer17ClipBatchRootInfoD1Ev(
    QSGBatchRenderer::ClipBatchRootInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qmatrix4x4.h>

//  QSGBatchRenderer::ClipBatchRootInfo::ClipBatchRootInfo()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ClipBatchRootInfo *ritual_ZN16QSGBatchRenderer17ClipBatchRootInfoC1Ev() {
  return new QSGBatchRenderer::ClipBatchRootInfo();
}

//  QSGBatchRenderer::ClipBatchRootInfo::ClipBatchRootInfo(const
//      QSGBatchRenderer::ClipBatchRootInfo &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::ClipBatchRootInfo *ritual_ZN16QSGBatchRenderer17ClipBatchRootInfoC1ERKS0_(
    const QSGBatchRenderer::ClipBatchRootInfo *other) {
  return new QSGBatchRenderer::ClipBatchRootInfo(*other);
}

//  reads the data member QMatrix4x4
//      QSGBatchRenderer::ClipBatchRootInfo::matrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_16QSGBatchRenderer17ClipBatchRootInfo6matrix(
    QSGBatchRenderer::ClipBatchRootInfo *self) {
  return &self->matrix;
}

//  writes the data member QMatrix4x4
//      QSGBatchRenderer::ClipBatchRootInfo::matrix
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer17ClipBatchRootInfo6matrix(
    QSGBatchRenderer::ClipBatchRootInfo *self,
    const QMatrix4x4 *value) {
  self->matrix = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::ClipBatchRootInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_ClipBatchRootInfo() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::ClipBatchRootInfo>());
}
