//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/vertexindexer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/vertexindexer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool VertexIndexer::PackedVertex::operator<(const PackedVertex that)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13VertexIndexer12PackedVertexltES0_(
    const VertexIndexer::PackedVertex *self,
    const VertexIndexer::PackedVertex *that) {
  return self->operator<(*that);
}

//  VertexIndexer::PackedVertex::~PackedVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN13VertexIndexer12PackedVertexD1Ev(
    VertexIndexer::PackedVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  VertexIndexer::PackedVertex::PackedVertex()
extern "C" Q_DECL_EXPORT
VertexIndexer::PackedVertex *ritual_ZN13VertexIndexer12PackedVertexC1Ev() {
  return new VertexIndexer::PackedVertex();
}

//  VertexIndexer::PackedVertex::PackedVertex(const
//      VertexIndexer::PackedVertex &other)
extern "C" Q_DECL_EXPORT
VertexIndexer::PackedVertex *ritual_ZN13VertexIndexer12PackedVertexC1ERKS0_(
    const VertexIndexer::PackedVertex *other) {
  return new VertexIndexer::PackedVertex(*other);
}

//  reads the data member QVector3D VertexIndexer::PackedVertex::position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13VertexIndexer12PackedVertex8position(
    VertexIndexer::PackedVertex *self) {
  return &self->position;
}

//  writes the data member QVector3D VertexIndexer::PackedVertex::position
extern "C" Q_DECL_EXPORT
void ritual_set_13VertexIndexer12PackedVertex8position(
    VertexIndexer::PackedVertex *self,
    const QVector3D *value) {
  self->position = *value;
}

//  reads the data member QVector2D VertexIndexer::PackedVertex::uv
extern "C" Q_DECL_EXPORT
QVector2D *ritual_get_13VertexIndexer12PackedVertex2uv(
    VertexIndexer::PackedVertex *self) {
  return &self->uv;
}

//  writes the data member QVector2D VertexIndexer::PackedVertex::uv
extern "C" Q_DECL_EXPORT
void ritual_set_13VertexIndexer12PackedVertex2uv(
    VertexIndexer::PackedVertex *self,
    const QVector2D *value) {
  self->uv = *value;
}

//  reads the data member QVector3D VertexIndexer::PackedVertex::normal
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_13VertexIndexer12PackedVertex6normal(
    VertexIndexer::PackedVertex *self) {
  return &self->normal;
}

//  writes the data member QVector3D VertexIndexer::PackedVertex::normal
extern "C" Q_DECL_EXPORT
void ritual_set_13VertexIndexer12PackedVertex6normal(
    VertexIndexer::PackedVertex *self,
    const QVector3D *value) {
  self->normal = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of VertexIndexer::PackedVertex, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_VertexIndexer_PackedVertex() {
  return new QMetaType(QMetaType::fromType<VertexIndexer::PackedVertex>());
}
