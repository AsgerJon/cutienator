//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGShaderCacheKey::QSSGShaderCacheKey(const QByteArray &key)
extern "C" Q_DECL_EXPORT
QSSGShaderCacheKey *ritual_ZN18QSSGShaderCacheKeyC1ERK10QByteArray(
    const QByteArray *key) {
  return new QSSGShaderCacheKey(*key);
}

//  QSSGShaderCacheKey::QSSGShaderCacheKey(const QSSGShaderCacheKey &other)
extern "C" Q_DECL_EXPORT
QSSGShaderCacheKey *ritual_ZN18QSSGShaderCacheKeyC1ERKS_(
    const QSSGShaderCacheKey *other) {
  return new QSSGShaderCacheKey(*other);
}

//  QSSGShaderCacheKey &QSSGShaderCacheKey::operator=(const
//      QSSGShaderCacheKey &other)
extern "C" Q_DECL_EXPORT
QSSGShaderCacheKey *ritual_ZN18QSSGShaderCacheKeyaSERKS_(
    QSSGShaderCacheKey *self,
    const QSSGShaderCacheKey *other) {
  return &(self->operator=(*other));
}

//  size_t QSSGShaderCacheKey::generateHashCode(const QByteArray &key,
//      QSSGShaderFeatures features)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN18QSSGShaderCacheKey16generateHashCodeERK10QByteArray18QSSGShaderFeatures(
    const QByteArray *key,
    const QSSGShaderFeatures *features) {
  return QSSGShaderCacheKey::generateHashCode(*key, *features);
}

//  void QSSGShaderCacheKey::updateHashCode()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShaderCacheKey14updateHashCodeEv(
    QSSGShaderCacheKey *self) {
  self->updateHashCode();
}

//  bool QSSGShaderCacheKey::operator==(const QSSGShaderCacheKey &inOther)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSSGShaderCacheKeyeqERKS_(
    const QSSGShaderCacheKey *self,
    const QSSGShaderCacheKey *inOther) {
  return self->operator==(*inOther);
}

//  QSSGShaderCacheKey::~QSSGShaderCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGShaderCacheKeyD1Ev(QSSGShaderCacheKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QSSGShaderCacheKey::m_key
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QSSGShaderCacheKey5m_key(QSSGShaderCacheKey *self) {
  return &self->m_key;
}

//  writes the data member QByteArray QSSGShaderCacheKey::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShaderCacheKey5m_key(
    QSSGShaderCacheKey *self,
    const QByteArray *value) {
  self->m_key = *value;
}

//  reads the data member QSSGShaderFeatures QSSGShaderCacheKey::m_features
extern "C" Q_DECL_EXPORT
QSSGShaderFeatures *ritual_get_18QSSGShaderCacheKey10m_features(
    QSSGShaderCacheKey *self) {
  return &self->m_features;
}

//  writes the data member QSSGShaderFeatures QSSGShaderCacheKey::m_features
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShaderCacheKey10m_features(
    QSSGShaderCacheKey *self,
    const QSSGShaderFeatures *value) {
  self->m_features = *value;
}

//  reads the data member size_t QSSGShaderCacheKey::m_hashCode
extern "C" Q_DECL_EXPORT
size_t ritual_get_18QSSGShaderCacheKey10m_hashCode(
    QSSGShaderCacheKey *self) {
  return self->m_hashCode;
}

//  writes the data member size_t QSSGShaderCacheKey::m_hashCode
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGShaderCacheKey10m_hashCode(
    QSSGShaderCacheKey *self,
    size_t value) {
  self->m_hashCode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderCacheKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderCacheKey() {
  return new QMetaType(QMetaType::fromType<QSSGShaderCacheKey>());
}
