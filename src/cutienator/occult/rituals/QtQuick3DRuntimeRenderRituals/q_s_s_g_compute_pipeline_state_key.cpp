//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGComputePipelineStateKey QSSGComputePipelineStateKey::create(const
//      QShader &shader, const QRhiShaderResourceBindings *srb)
extern "C" Q_DECL_EXPORT
QSSGComputePipelineStateKey *ritual_ZN27QSSGComputePipelineStateKey6createERK7QShaderPK26QRhiShaderResourceBindings(
    const QShader *shader,
    const QRhiShaderResourceBindings *srb) {
  return new QSSGComputePipelineStateKey(
      QSSGComputePipelineStateKey::create(
          *shader,
          srb));
}

//  QSSGComputePipelineStateKey::~QSSGComputePipelineStateKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSSGComputePipelineStateKeyD1Ev(
    QSSGComputePipelineStateKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGComputePipelineStateKey::QSSGComputePipelineStateKey()
extern "C" Q_DECL_EXPORT
QSSGComputePipelineStateKey *ritual_ZN27QSSGComputePipelineStateKeyC1Ev() {
  return new QSSGComputePipelineStateKey();
}

//  QSSGComputePipelineStateKey::QSSGComputePipelineStateKey(const
//      QSSGComputePipelineStateKey &other)
extern "C" Q_DECL_EXPORT
QSSGComputePipelineStateKey *ritual_ZN27QSSGComputePipelineStateKeyC1ERKS_(
    const QSSGComputePipelineStateKey *other) {
  return new QSSGComputePipelineStateKey(*other);
}

//  reads the data member QShader QSSGComputePipelineStateKey::shader
extern "C" Q_DECL_EXPORT
QShader *ritual_get_27QSSGComputePipelineStateKey6shader(
    QSSGComputePipelineStateKey *self) {
  return &self->shader;
}

//  writes the data member QShader QSSGComputePipelineStateKey::shader
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGComputePipelineStateKey6shader(
    QSSGComputePipelineStateKey *self,
    const QShader *value) {
  self->shader = *value;
}

//  reads the data member QVector<quint32>
//      QSSGComputePipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_27QSSGComputePipelineStateKey20srbLayoutDescription(
    QSSGComputePipelineStateKey *self) {
  return &self->srbLayoutDescription;
}

//  writes the data member QVector<quint32>
//      QSSGComputePipelineStateKey::srbLayoutDescription
extern "C" Q_DECL_EXPORT
void ritual_set_27QSSGComputePipelineStateKey20srbLayoutDescription(
    QSSGComputePipelineStateKey *self,
    const QList<unsigned int> *value) {
  self->srbLayoutDescription = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>:
//      QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>()
extern "C" Q_DECL_EXPORT
QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *ritual_map_make_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr() {
  return new QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>();
}

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>: insert(const
//      Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr(
    QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *self,
    const QSSGComputePipelineStateKey *key,
    QRhiComputePipeline *value) {
  self->insert(*key, value);
}

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr(
    const QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *self) {
  return self->size();
}

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QSSGComputePipelineStateKey *ritual_map_key_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr(
    const QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *self,
    long long index) {
  return new QSSGComputePipelineStateKey(*std::next(self->keyBegin(), index));
}

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_map_value_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr(
    const QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>: contains(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr(
    const QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *self,
    const QSSGComputePipelineStateKey *key) {
  return self->contains(*key);
}

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>: value(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
QRhiComputePipeline *ritual_map_get_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr(
    const QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *self,
    const QSSGComputePipelineStateKey *key) {
  return self->value(*key);
}

//  QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr(
    QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGComputePipelineStateKey, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGComputePipelineStateKey() {
  return new QMetaType(QMetaType::fromType<QSSGComputePipelineStateKey>());
}

//  the QMetaType of QHash<QSSGComputePipelineStateKey, QRhiComputePipeline
//      *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>>());
}

//  the QMetaAssociation of QHash<QSSGComputePipelineStateKey,
//      QRhiComputePipeline *>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSSGComputePipelineStateKey_QRhiComputePipeline_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSSGComputePipelineStateKey, QRhiComputePipeline *>>());
}
