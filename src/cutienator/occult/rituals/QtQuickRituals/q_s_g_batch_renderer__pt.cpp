//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qmatrix4x4.h>

//  void QSGBatchRenderer::Pt::map(const QMatrix4x4 &mat)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer2Pt3mapERK10QMatrix4x4(
    QSGBatchRenderer::Pt *self,
    const QMatrix4x4 *mat) {
  self->map(*mat);
}

//  void QSGBatchRenderer::Pt::set(float nx, float ny)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer2Pt3setEff(
    QSGBatchRenderer::Pt *self,
    float nx,
    float ny) {
  self->set(nx, ny);
}

//  QSGBatchRenderer::Pt::~Pt()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer2PtD1Ev(QSGBatchRenderer::Pt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::Pt::Pt()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Pt *ritual_ZN16QSGBatchRenderer2PtC1Ev() {
  return new QSGBatchRenderer::Pt();
}

//  QSGBatchRenderer::Pt::Pt(const QSGBatchRenderer::Pt &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Pt *ritual_ZN16QSGBatchRenderer2PtC1ERKS0_(
    const QSGBatchRenderer::Pt *other) {
  return new QSGBatchRenderer::Pt(*other);
}

//  reads the data member float QSGBatchRenderer::Pt::x
extern "C" Q_DECL_EXPORT
float ritual_get_16QSGBatchRenderer2Pt1x(QSGBatchRenderer::Pt *self) {
  return self->x;
}

//  writes the data member float QSGBatchRenderer::Pt::x
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer2Pt1x(
    QSGBatchRenderer::Pt *self,
    float value) {
  self->x = value;
}

//  reads the data member float QSGBatchRenderer::Pt::y
extern "C" Q_DECL_EXPORT
float ritual_get_16QSGBatchRenderer2Pt1y(QSGBatchRenderer::Pt *self) {
  return self->y;
}

//  writes the data member float QSGBatchRenderer::Pt::y
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer2Pt1y(
    QSGBatchRenderer::Pt *self,
    float value) {
  self->y = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Pt, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Pt() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Pt>());
}
