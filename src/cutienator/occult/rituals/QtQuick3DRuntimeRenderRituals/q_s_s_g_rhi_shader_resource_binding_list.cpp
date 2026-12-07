//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSSGRhiShaderResourceBindingList::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingList5clearEv(
    QSSGRhiShaderResourceBindingList *self) {
  self->clear();
}

//  QSSGRhiShaderResourceBindingList::QSSGRhiShaderResourceBindingList()
extern "C" Q_DECL_EXPORT
QSSGRhiShaderResourceBindingList *ritual_ZN32QSSGRhiShaderResourceBindingListC1Ev() {
  return new QSSGRhiShaderResourceBindingList();
}

//  QSSGRhiShaderResourceBindingList::QSSGRhiShaderResourceBindingList(const
//      QSSGRhiShaderResourceBindingList &other)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderResourceBindingList *ritual_ZN32QSSGRhiShaderResourceBindingListC1ERKS_(
    const QSSGRhiShaderResourceBindingList *other) {
  return new QSSGRhiShaderResourceBindingList(*other);
}

//  QSSGRhiShaderResourceBindingList
//      &QSSGRhiShaderResourceBindingList::operator=(const
//      QSSGRhiShaderResourceBindingList &other)
extern "C" Q_DECL_EXPORT
QSSGRhiShaderResourceBindingList *ritual_ZN32QSSGRhiShaderResourceBindingListaSERKS_(
    QSSGRhiShaderResourceBindingList *self,
    const QSSGRhiShaderResourceBindingList *other) {
  return &(self->operator=(*other));
}

//  void QSSGRhiShaderResourceBindingList::addUniformBuffer(int binding,
//      QRhiShaderResourceBinding::StageFlags stage, QRhiBuffer *buf, int
//      offset, int size, bool hasDynamicOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingList16addUniformBufferEi6QFlagsIN25QRhiShaderResourceBinding9StageFlagEEP10QRhiBufferiib(
    QSSGRhiShaderResourceBindingList *self,
    int binding,
    int stage,
    QRhiBuffer *buf,
    int offset,
    int size,
    bool hasDynamicOffset) {
  self->addUniformBuffer(
      binding,
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
      buf,
      offset,
      size,
      hasDynamicOffset);
}

//  void QSSGRhiShaderResourceBindingList::addTexture(int binding,
//      QRhiShaderResourceBinding::StageFlags stage, QRhiTexture *tex,
//      QRhiSampler *sampler)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingList10addTextureEi6QFlagsIN25QRhiShaderResourceBinding9StageFlagEEP11QRhiTextureP11QRhiSampler(
    QSSGRhiShaderResourceBindingList *self,
    int binding,
    int stage,
    QRhiTexture *tex,
    QRhiSampler *sampler) {
  self->addTexture(
      binding,
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
      tex,
      sampler);
}

//  void QSSGRhiShaderResourceBindingList::addImageLoad(int binding,
//      QRhiShaderResourceBinding::StageFlags stage, QRhiTexture *tex, int
//      level)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingList12addImageLoadEi6QFlagsIN25QRhiShaderResourceBinding9StageFlagEEP11QRhiTexturei(
    QSSGRhiShaderResourceBindingList *self,
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  self->addImageLoad(
      binding,
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
      tex,
      level);
}

//  void QSSGRhiShaderResourceBindingList::addImageStore(int binding,
//      QRhiShaderResourceBinding::StageFlags stage, QRhiTexture *tex, int
//      level)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingList13addImageStoreEi6QFlagsIN25QRhiShaderResourceBinding9StageFlagEEP11QRhiTexturei(
    QSSGRhiShaderResourceBindingList *self,
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  self->addImageStore(
      binding,
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
      tex,
      level);
}

//  void QSSGRhiShaderResourceBindingList::addImageLoadStore(int binding,
//      QRhiShaderResourceBinding::StageFlags stage, QRhiTexture *tex, int
//      level)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingList17addImageLoadStoreEi6QFlagsIN25QRhiShaderResourceBinding9StageFlagEEP11QRhiTexturei(
    QSSGRhiShaderResourceBindingList *self,
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  self->addImageLoadStore(
      binding,
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
      tex,
      level);
}

//  void QSSGRhiShaderResourceBindingList::addStorageBuffer(int binding,
//      QRhiShaderResourceBinding::StageFlags stage, QRhiBuffer *buf, int
//      offset, int size, bool hasDynamicOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingList16addStorageBufferEi6QFlagsIN25QRhiShaderResourceBinding9StageFlagEEP10QRhiBufferiib(
    QSSGRhiShaderResourceBindingList *self,
    int binding,
    int stage,
    QRhiBuffer *buf,
    int offset,
    int size,
    bool hasDynamicOffset) {
  self->addStorageBuffer(
      binding,
      QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
      buf,
      offset,
      size,
      hasDynamicOffset);
}

//  QSSGRhiShaderResourceBindingList::~QSSGRhiShaderResourceBindingList()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QSSGRhiShaderResourceBindingListD1Ev(
    QSSGRhiShaderResourceBindingList *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QSSGRhiShaderResourceBindingList::p
extern "C" Q_DECL_EXPORT
int ritual_get_32QSSGRhiShaderResourceBindingList1p(
    QSSGRhiShaderResourceBindingList *self) {
  return self->p;
}

//  writes the data member int QSSGRhiShaderResourceBindingList::p
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGRhiShaderResourceBindingList1p(
    QSSGRhiShaderResourceBindingList *self,
    int value) {
  self->p = value;
}

//  reads the data member size_t QSSGRhiShaderResourceBindingList::h
extern "C" Q_DECL_EXPORT
size_t ritual_get_32QSSGRhiShaderResourceBindingList1h(
    QSSGRhiShaderResourceBindingList *self) {
  return self->h;
}

//  writes the data member size_t QSSGRhiShaderResourceBindingList::h
extern "C" Q_DECL_EXPORT
void ritual_set_32QSSGRhiShaderResourceBindingList1h(
    QSSGRhiShaderResourceBindingList *self,
    size_t value) {
  self->h = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings
//      *>()
extern "C" Q_DECL_EXPORT
QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *ritual_map_make_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr() {
  return new QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>();
}

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr(
    QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *self,
    const QSSGRhiShaderResourceBindingList *key,
    QRhiShaderResourceBindings *value) {
  self->insert(*key, value);
}

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr(
    const QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *self) {
  return self->size();
}

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      the key at a place
extern "C" Q_DECL_EXPORT
QSSGRhiShaderResourceBindingList *ritual_map_key_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr(
    const QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *self,
    long long index) {
  return new QSSGRhiShaderResourceBindingList(*std::next(self->keyBegin(), index));
}

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      the value at a place
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_map_value_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr(
    const QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr(
    const QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *self,
    const QSSGRhiShaderResourceBindingList *key) {
  return self->contains(*key);
}

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      value(const Key &key) const
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_map_get_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr(
    const QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *self,
    const QSSGRhiShaderResourceBindingList *key) {
  return self->value(*key);
}

//  QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>:
//      ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr(
    QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiShaderResourceBindingList, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiShaderResourceBindingList() {
  return new QMetaType(QMetaType::fromType<QSSGRhiShaderResourceBindingList>());
}

//  the QMetaType of QHash<QSSGRhiShaderResourceBindingList,
//      QRhiShaderResourceBindings *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>>());
}

//  the QMetaAssociation of QHash<QSSGRhiShaderResourceBindingList,
//      QRhiShaderResourceBindings *>, as QMetaAssociation::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QSSGRhiShaderResourceBindingList_QRhiShaderResourceBindings_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QSSGRhiShaderResourceBindingList, QRhiShaderResourceBindings *>>());
}
