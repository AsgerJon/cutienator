//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermesh_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderSubset::QSSGRenderSubset()
extern "C" Q_DECL_EXPORT
QSSGRenderSubset *ritual_ZN16QSSGRenderSubsetC1Ev() {
  return new QSSGRenderSubset();
}

//  QSSGRenderSubset::QSSGRenderSubset(const QSSGRenderSubset &inOther)
extern "C" Q_DECL_EXPORT
QSSGRenderSubset *ritual_ZN16QSSGRenderSubsetC1ERKS_(
    const QSSGRenderSubset *inOther) {
  return new QSSGRenderSubset(*inOther);
}

//  QSSGRenderSubset &QSSGRenderSubset::operator=(const QSSGRenderSubset
//      &inOther)
extern "C" Q_DECL_EXPORT
QSSGRenderSubset *ritual_ZN16QSSGRenderSubsetaSERKS_(
    QSSGRenderSubset *self,
    const QSSGRenderSubset *inOther) {
  return &(self->operator=(*inOther));
}

//  quint32 QSSGRenderSubset::lodCount(int lodLevel) const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK16QSSGRenderSubset8lodCountEi(
    const QSSGRenderSubset *self,
    int lodLevel) {
  return self->lodCount(lodLevel);
}

//  quint32 QSSGRenderSubset::lodOffset(int lodLevel) const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK16QSSGRenderSubset9lodOffsetEi(
    const QSSGRenderSubset *self,
    int lodLevel) {
  return self->lodOffset(lodLevel);
}

//  QSSGRenderSubset::~QSSGRenderSubset()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderSubsetD1Ev(QSSGRenderSubset *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/private/qssgbounds3_p.h>
#include <QtQuick3DUtils/private/qssgmeshbvh_p.h>
#include <QtCore/qlist.h>

//  reads the data member quint32 QSSGRenderSubset::count
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSSGRenderSubset5count(QSSGRenderSubset *self) {
  return self->count;
}

//  writes the data member quint32 QSSGRenderSubset::count
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset5count(
    QSSGRenderSubset *self,
    quint32 value) {
  self->count = value;
}

//  reads the data member quint32 QSSGRenderSubset::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSSGRenderSubset6offset(QSSGRenderSubset *self) {
  return self->offset;
}

//  writes the data member quint32 QSSGRenderSubset::offset
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset6offset(
    QSSGRenderSubset *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member QSSGBounds3 QSSGRenderSubset::bounds
extern "C" Q_DECL_EXPORT
QSSGBounds3 *ritual_get_16QSSGRenderSubset6bounds(QSSGRenderSubset *self) {
  return &self->bounds;
}

//  writes the data member QSSGBounds3 QSSGRenderSubset::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset6bounds(
    QSSGRenderSubset *self,
    const QSSGBounds3 *value) {
  self->bounds = *value;
}

//  reads the data member QSSGMeshBVHNode::Handle QSSGRenderSubset::bvhRoot
extern "C" Q_DECL_EXPORT
QSSGMeshBVHNode::Handle *ritual_get_16QSSGRenderSubset7bvhRoot(
    QSSGRenderSubset *self) {
  return &self->bvhRoot;
}

//  writes the data member QSSGMeshBVHNode::Handle QSSGRenderSubset::bvhRoot
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset7bvhRoot(
    QSSGRenderSubset *self,
    const QSSGMeshBVHNode::Handle *value) {
  self->bvhRoot = *value;
}

//  reads the data member QVector<Lod> QSSGRenderSubset::lods
extern "C" Q_DECL_EXPORT
QList<QSSGRenderSubset::Lod> *ritual_get_16QSSGRenderSubset4lods(
    QSSGRenderSubset *self) {
  return &self->lods;
}

//  writes the data member QVector<Lod> QSSGRenderSubset::lods
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset4lods(
    QSSGRenderSubset *self,
    const QList<QSSGRenderSubset::Lod> *value) {
  self->lods = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSSGRenderSubset>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderSubset> *ritual_list_make_QSSGRenderSubset() {
  return new QList<QSSGRenderSubset>();
}

//  void QList<QSSGRenderSubset>::append(const QSSGRenderSubset &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderSubset(
    QList<QSSGRenderSubset> *self,
    const QSSGRenderSubset *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderSubset>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderSubset(
    const QList<QSSGRenderSubset> *self) {
  return self->size();
}

//  const QSSGRenderSubset &QList<QSSGRenderSubset>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderSubset *ritual_list_at_QSSGRenderSubset(
    const QList<QSSGRenderSubset> *self,
    long long index) {
  return new QSSGRenderSubset(self->at(index));
}

//  QList<QSSGRenderSubset>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderSubset(QList<QSSGRenderSubset> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderSubset, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderSubset() {
  return new QMetaType(QMetaType::fromType<QSSGRenderSubset>());
}

//  the QMetaType of QList<QSSGRenderSubset>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderSubset() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderSubset>>());
}

//  the QMetaSequence of QList<QSSGRenderSubset>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderSubset() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderSubset>>());
}
