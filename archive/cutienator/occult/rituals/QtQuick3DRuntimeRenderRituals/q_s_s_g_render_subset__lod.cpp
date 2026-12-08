//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermesh_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderSubset::Lod::~Lod()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSSGRenderSubset3LodD1Ev(QSSGRenderSubset::Lod *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderSubset::Lod::Lod()
extern "C" Q_DECL_EXPORT
QSSGRenderSubset::Lod *ritual_ZN16QSSGRenderSubset3LodC1Ev() {
  return new QSSGRenderSubset::Lod();
}

//  QSSGRenderSubset::Lod::Lod(const QSSGRenderSubset::Lod &other)
extern "C" Q_DECL_EXPORT
QSSGRenderSubset::Lod *ritual_ZN16QSSGRenderSubset3LodC1ERKS0_(
    const QSSGRenderSubset::Lod *other) {
  return new QSSGRenderSubset::Lod(*other);
}

//  reads the data member quint32 QSSGRenderSubset::Lod::count
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSSGRenderSubset3Lod5count(
    QSSGRenderSubset::Lod *self) {
  return self->count;
}

//  writes the data member quint32 QSSGRenderSubset::Lod::count
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset3Lod5count(
    QSSGRenderSubset::Lod *self,
    quint32 value) {
  self->count = value;
}

//  reads the data member quint32 QSSGRenderSubset::Lod::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_16QSSGRenderSubset3Lod6offset(
    QSSGRenderSubset::Lod *self) {
  return self->offset;
}

//  writes the data member quint32 QSSGRenderSubset::Lod::offset
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset3Lod6offset(
    QSSGRenderSubset::Lod *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member float QSSGRenderSubset::Lod::distance
extern "C" Q_DECL_EXPORT
float ritual_get_16QSSGRenderSubset3Lod8distance(
    QSSGRenderSubset::Lod *self) {
  return self->distance;
}

//  writes the data member float QSSGRenderSubset::Lod::distance
extern "C" Q_DECL_EXPORT
void ritual_set_16QSSGRenderSubset3Lod8distance(
    QSSGRenderSubset::Lod *self,
    float value) {
  self->distance = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderSubset::Lod>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderSubset::Lod> *ritual_list_make_QSSGRenderSubset__Lod() {
  return new QList<QSSGRenderSubset::Lod>();
}

//  void QList<QSSGRenderSubset::Lod>::append(const QSSGRenderSubset::Lod
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderSubset__Lod(
    QList<QSSGRenderSubset::Lod> *self,
    const QSSGRenderSubset::Lod *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderSubset::Lod>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderSubset__Lod(
    const QList<QSSGRenderSubset::Lod> *self) {
  return self->size();
}

//  const QSSGRenderSubset::Lod &QList<QSSGRenderSubset::Lod>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QSSGRenderSubset::Lod *ritual_list_at_QSSGRenderSubset__Lod(
    const QList<QSSGRenderSubset::Lod> *self,
    long long index) {
  return new QSSGRenderSubset::Lod(self->at(index));
}

//  QList<QSSGRenderSubset::Lod>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderSubset__Lod(
    QList<QSSGRenderSubset::Lod> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderSubset::Lod, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderSubset_Lod() {
  return new QMetaType(QMetaType::fromType<QSSGRenderSubset::Lod>());
}

//  the QMetaType of QList<QSSGRenderSubset::Lod>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderSubset__Lod() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderSubset::Lod>>());
}

//  the QMetaSequence of QList<QSSGRenderSubset::Lod>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderSubset__Lod() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderSubset::Lod>>());
}
