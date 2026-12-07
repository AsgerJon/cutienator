//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadowmap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShadowMapEntry::AtlasEntry::~AtlasEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShadowMapEntry10AtlasEntryD1Ev(
    QSSGShadowMapEntry::AtlasEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShadowMapEntry::AtlasEntry::AtlasEntry()
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry::AtlasEntry *ritual_ZN18QSSGShadowMapEntry10AtlasEntryC1Ev() {
  return new QSSGShadowMapEntry::AtlasEntry();
}

//  QSSGShadowMapEntry::AtlasEntry::AtlasEntry(const
//      QSSGShadowMapEntry::AtlasEntry &other)
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry::AtlasEntry *ritual_ZN18QSSGShadowMapEntry10AtlasEntryC1ERKS0_(
    const QSSGShadowMapEntry::AtlasEntry *other) {
  return new QSSGShadowMapEntry::AtlasEntry(*other);
}

//  reads the data member int QSSGShadowMapEntry::AtlasEntry::layerIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGShadowMapEntry10AtlasEntry10layerIndex(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->layerIndex;
}

//  writes the data member int QSSGShadowMapEntry::AtlasEntry::layerIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry10layerIndex(
    QSSGShadowMapEntry::AtlasEntry *self,
    int value) {
  self->layerIndex = value;
}

//  reads the data member float QSSGShadowMapEntry::AtlasEntry::uOffset
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGShadowMapEntry10AtlasEntry7uOffset(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->uOffset;
}

//  writes the data member float QSSGShadowMapEntry::AtlasEntry::uOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry7uOffset(
    QSSGShadowMapEntry::AtlasEntry *self,
    float value) {
  self->uOffset = value;
}

//  reads the data member float QSSGShadowMapEntry::AtlasEntry::vOffset
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGShadowMapEntry10AtlasEntry7vOffset(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->vOffset;
}

//  writes the data member float QSSGShadowMapEntry::AtlasEntry::vOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry7vOffset(
    QSSGShadowMapEntry::AtlasEntry *self,
    float value) {
  self->vOffset = value;
}

//  reads the data member float QSSGShadowMapEntry::AtlasEntry::uvScale
extern "C" Q_DECL_EXPORT
float ritual_get_18QSSGShadowMapEntry10AtlasEntry7uvScale(
    QSSGShadowMapEntry::AtlasEntry *self) {
  return self->uvScale;
}

//  writes the data member float QSSGShadowMapEntry::AtlasEntry::uvScale
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShadowMapEntry10AtlasEntry7uvScale(
    QSSGShadowMapEntry::AtlasEntry *self,
    float value) {
  self->uvScale = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGShadowMapEntry::AtlasEntry>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGShadowMapEntry::AtlasEntry> *ritual_list_make_QSSGShadowMapEntry__AtlasEntry() {
  return new QList<QSSGShadowMapEntry::AtlasEntry>();
}

//  void QList<QSSGShadowMapEntry::AtlasEntry>::append(const
//      QSSGShadowMapEntry::AtlasEntry &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGShadowMapEntry__AtlasEntry(
    QList<QSSGShadowMapEntry::AtlasEntry> *self,
    const QSSGShadowMapEntry::AtlasEntry *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGShadowMapEntry::AtlasEntry>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGShadowMapEntry__AtlasEntry(
    const QList<QSSGShadowMapEntry::AtlasEntry> *self) {
  return self->size();
}

//  const QSSGShadowMapEntry::AtlasEntry
//      &QList<QSSGShadowMapEntry::AtlasEntry>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGShadowMapEntry::AtlasEntry *ritual_list_at_QSSGShadowMapEntry__AtlasEntry(
    const QList<QSSGShadowMapEntry::AtlasEntry> *self,
    long long index) {
  return new QSSGShadowMapEntry::AtlasEntry(self->at(index));
}

//  QList<QSSGShadowMapEntry::AtlasEntry>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGShadowMapEntry__AtlasEntry(
    QList<QSSGShadowMapEntry::AtlasEntry> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShadowMapEntry::AtlasEntry, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShadowMapEntry_AtlasEntry() {
  return new QMetaType(QMetaType::fromType<QSSGShadowMapEntry::AtlasEntry>());
}

//  the QMetaType of QList<QSSGShadowMapEntry::AtlasEntry>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGShadowMapEntry__AtlasEntry() {
  return new QMetaType(QMetaType::fromType<QList<QSSGShadowMapEntry::AtlasEntry>>());
}

//  the QMetaSequence of QList<QSSGShadowMapEntry::AtlasEntry>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGShadowMapEntry__AtlasEntry() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGShadowMapEntry::AtlasEntry>>());
}
