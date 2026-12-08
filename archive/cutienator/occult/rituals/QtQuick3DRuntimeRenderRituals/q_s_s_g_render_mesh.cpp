//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermesh_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderMesh::QSSGRenderMesh(QSSGRenderDrawMode inDrawMode,
//      QSSGRenderWinding inWinding)
extern "C" Q_DECL_EXPORT
QSSGRenderMesh *ritual_ZN14QSSGRenderMeshC1E18QSSGRenderDrawMode17QSSGRenderWinding(
    QSSGRenderDrawMode inDrawMode,
    QSSGRenderWinding inWinding) {
  return new QSSGRenderMesh(inDrawMode, inWinding);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>
#include <QtCore/qlist.h>

//  reads the data member QVector<QSSGRenderSubset> QSSGRenderMesh::subsets
extern "C" Q_DECL_EXPORT
QList<QSSGRenderSubset> *ritual_get_14QSSGRenderMesh7subsets(
    QSSGRenderMesh *self) {
  return &self->subsets;
}

//  writes the data member QVector<QSSGRenderSubset> QSSGRenderMesh::subsets
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderMesh7subsets(
    QSSGRenderMesh *self,
    const QList<QSSGRenderSubset> *value) {
  self->subsets = *value;
}

//  reads the data member QSSGRenderDrawMode QSSGRenderMesh::drawMode
extern "C" Q_DECL_EXPORT
QSSGRenderDrawMode ritual_get_14QSSGRenderMesh8drawMode(
    QSSGRenderMesh *self) {
  return self->drawMode;
}

//  writes the data member QSSGRenderDrawMode QSSGRenderMesh::drawMode
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderMesh8drawMode(
    QSSGRenderMesh *self,
    QSSGRenderDrawMode value) {
  self->drawMode = value;
}

//  reads the data member QSSGRenderWinding QSSGRenderMesh::winding
extern "C" Q_DECL_EXPORT
QSSGRenderWinding ritual_get_14QSSGRenderMesh7winding(QSSGRenderMesh *self) {
  return self->winding;
}

//  writes the data member QSSGRenderWinding QSSGRenderMesh::winding
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderMesh7winding(
    QSSGRenderMesh *self,
    QSSGRenderWinding value) {
  self->winding = value;
}

//  reads the data member QSize QSSGRenderMesh::lightmapSizeHint
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14QSSGRenderMesh16lightmapSizeHint(QSSGRenderMesh *self) {
  return &self->lightmapSizeHint;
}

//  writes the data member QSize QSSGRenderMesh::lightmapSizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderMesh16lightmapSizeHint(
    QSSGRenderMesh *self,
    const QSize *value) {
  self->lightmapSizeHint = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QSSGRenderMesh *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderMesh *> *ritual_qset_make_QSSGRenderMesh_ptr() {
  return new QSet<QSSGRenderMesh *>();
}

//  void QSet<QSSGRenderMesh *>::insert(const QSSGRenderMesh * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QSSGRenderMesh_ptr(
    QSet<QSSGRenderMesh *> *self,
    QSSGRenderMesh *element) {
  self->insert(element);
}

//  qsizetype QSet<QSSGRenderMesh *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QSSGRenderMesh_ptr(
    const QSet<QSSGRenderMesh *> *self) {
  return self->size();
}

//  const QSSGRenderMesh * &QSet<QSSGRenderMesh
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QSSGRenderMesh *ritual_qset_at_QSSGRenderMesh_ptr(
    const QSet<QSSGRenderMesh *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QSSGRenderMesh *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QSSGRenderMesh_ptr(QSet<QSSGRenderMesh *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderMesh, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderMesh() {
  return new QMetaType(QMetaType::fromType<QSSGRenderMesh>());
}

//  the QMetaType of QSet<QSSGRenderMesh *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QSSGRenderMesh_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QSSGRenderMesh *>>());
}

//  the QMetaSequence of QSet<QSSGRenderMesh *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QSSGRenderMesh_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QSSGRenderMesh *>>());
}
