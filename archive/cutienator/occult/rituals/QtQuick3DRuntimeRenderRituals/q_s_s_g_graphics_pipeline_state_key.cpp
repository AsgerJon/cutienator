//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGGraphicsPipelineStateKey QSSGGraphicsPipelineStateKey::create(const
//      QSSGRhiGraphicsPipelineState &state, const QRhiRenderPassDescriptor
//      *rpDesc, const QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
QSSGGraphicsPipelineStateKey *ritual_ZN28QSSGGraphicsPipelineStateKey6createERK28QSSGRhiGraphicsPipelineStatePK24QRhiRenderPassDescriptorPK26QRhiShaderResourceBindings(
    const QSSGRhiGraphicsPipelineState *state,
    const QRhiRenderPassDescriptor *rpDesc,
    const QRhiShaderResourceBindings *srb) {
  return new QSSGGraphicsPipelineStateKey(
      QSSGGraphicsPipelineStateKey::create(
          *state,
          rpDesc,
          srb));
}

//  QSSGGraphicsPipelineStateKey::~QSSGGraphicsPipelineStateKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QSSGGraphicsPipelineStateKeyD1Ev(
    QSSGGraphicsPipelineStateKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey()
extern "C" Q_DECL_EXPORT
QSSGGraphicsPipelineStateKey *ritual_ZN28QSSGGraphicsPipelineStateKeyC1Ev() {
  return new QSSGGraphicsPipelineStateKey();
}

//  QSSGGraphicsPipelineStateKey::QSSGGraphicsPipelineStateKey(const
//      QSSGGraphicsPipelineStateKey &other)
extern "C" Q_DECL_EXPORT
QSSGGraphicsPipelineStateKey *ritual_ZN28QSSGGraphicsPipelineStateKeyC1ERKS_(
    const QSSGGraphicsPipelineStateKey *other) {
  return new QSSGGraphicsPipelineStateKey(*other);
}

//  reads the data member QSSGRhiGraphicsPipelineState
//      QSSGGraphicsPipelineStateKey::state
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_get_28QSSGGraphicsPipelineStateKey5state(
    QSSGGraphicsPipelineStateKey *self) {
  return &self->state;
}

//  writes the data member QSSGRhiGraphicsPipelineState
//      QSSGGraphicsPipelineStateKey::state
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGGraphicsPipelineStateKey5state(
    QSSGGraphicsPipelineStateKey *self,
    const QSSGRhiGraphicsPipelineState *value) {
  self->state = *value;
}

//  reads the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::renderTargetDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_28QSSGGraphicsPipelineStateKey23renderTargetDescription(
    QSSGGraphicsPipelineStateKey *self) {
  return &self->renderTargetDescription;
}

//  writes the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::renderTargetDescription
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGGraphicsPipelineStateKey23renderTargetDescription(
    QSSGGraphicsPipelineStateKey *self,
    const QList<unsigned int> *value) {
  self->renderTargetDescription = *value;
}

//  reads the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_28QSSGGraphicsPipelineStateKey20srbLayoutDescription(
    QSSGGraphicsPipelineStateKey *self) {
  return &self->srbLayoutDescription;
}

//  writes the data member QVector<quint32>
//      QSSGGraphicsPipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
void ritual_set_28QSSGGraphicsPipelineStateKey20srbLayoutDescription(
    QSSGGraphicsPipelineStateKey *self,
    const QList<unsigned int> *value) {
  self->srbLayoutDescription = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>:
//      QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>()
extern "C" Q_DECL_EXPORT
QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *ritual_map_make_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr() {
  return new QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>();
}

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>: insert(const
//      Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr(
    QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *self,
    const QSSGGraphicsPipelineStateKey *key,
    QRhiGraphicsPipeline *value) {
  self->insert(*key, value);
}

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr(
    const QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *self) {
  return self->size();
}

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QSSGGraphicsPipelineStateKey *ritual_map_key_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr(
    const QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *self,
    long long index) {
  return new QSSGGraphicsPipelineStateKey(*std::next(self->keyBegin(), index));
}

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>: the value at
//      a place
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_map_value_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr(
    const QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>:
//      contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr(
    const QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *self,
    const QSSGGraphicsPipelineStateKey *key) {
  return self->contains(*key);
}

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>: value(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_map_get_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr(
    const QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *self,
    const QSSGGraphicsPipelineStateKey *key) {
  return self->value(*key);
}

//  QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr(
    QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGGraphicsPipelineStateKey, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGGraphicsPipelineStateKey() {
  return new QMetaType(QMetaType::fromType<QSSGGraphicsPipelineStateKey>());
}

//  the QMetaType of QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline
//      *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>>());
}

//  the QMetaAssociation of QHash<QSSGGraphicsPipelineStateKey,
//      QRhiGraphicsPipeline *>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSSGGraphicsPipelineStateKey_QRhiGraphicsPipeline_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSSGGraphicsPipelineStateKey, QRhiGraphicsPipeline *>>());
}
