//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGBatchRenderer::DrawSet::DrawSet(int v, int z, int i)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::DrawSet *ritual_ZN16QSGBatchRenderer7DrawSetC1Eiii(
    int v,
    int z,
    int i) {
  return new QSGBatchRenderer::DrawSet(v, z, i);
}

//  QSGBatchRenderer::DrawSet::DrawSet()
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::DrawSet *ritual_ZN16QSGBatchRenderer7DrawSetC1Ev() {
  return new QSGBatchRenderer::DrawSet();
}

//  QSGBatchRenderer::DrawSet::~DrawSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer7DrawSetD1Ev(
    QSGBatchRenderer::DrawSet *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGBatchRenderer::DrawSet::DrawSet(const QSGBatchRenderer::DrawSet
//      &other)
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::DrawSet *ritual_ZN16QSGBatchRenderer7DrawSetC1ERKS0_(
    const QSGBatchRenderer::DrawSet *other) {
  return new QSGBatchRenderer::DrawSet(*other);
}

//  reads the data member int QSGBatchRenderer::DrawSet::vertices
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7DrawSet8vertices(
    QSGBatchRenderer::DrawSet *self) {
  return self->vertices;
}

//  writes the data member int QSGBatchRenderer::DrawSet::vertices
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7DrawSet8vertices(
    QSGBatchRenderer::DrawSet *self,
    int value) {
  self->vertices = value;
}

//  reads the data member int QSGBatchRenderer::DrawSet::zorders
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7DrawSet7zorders(
    QSGBatchRenderer::DrawSet *self) {
  return self->zorders;
}

//  writes the data member int QSGBatchRenderer::DrawSet::zorders
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7DrawSet7zorders(
    QSGBatchRenderer::DrawSet *self,
    int value) {
  self->zorders = value;
}

//  reads the data member int QSGBatchRenderer::DrawSet::indices
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7DrawSet7indices(
    QSGBatchRenderer::DrawSet *self) {
  return self->indices;
}

//  writes the data member int QSGBatchRenderer::DrawSet::indices
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7DrawSet7indices(
    QSGBatchRenderer::DrawSet *self,
    int value) {
  self->indices = value;
}

//  reads the data member int QSGBatchRenderer::DrawSet::indexCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QSGBatchRenderer7DrawSet10indexCount(
    QSGBatchRenderer::DrawSet *self) {
  return self->indexCount;
}

//  writes the data member int QSGBatchRenderer::DrawSet::indexCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer7DrawSet10indexCount(
    QSGBatchRenderer::DrawSet *self,
    int value) {
  self->indexCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::DrawSet, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_DrawSet() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::DrawSet>());
}
