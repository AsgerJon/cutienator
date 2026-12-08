//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhieffectsystem_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhieffectsystem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  size_t QSSGEffectSceneCacheKey::generateHashCode(const QByteArray
//      &shaderPathKey, quintptr cmd, int ubufIndex)
extern "C" Q_DECL_EXPORT
size_t ritual_ZN23QSSGEffectSceneCacheKey16generateHashCodeERK10QByteArrayyi(
    const QByteArray *shaderPathKey,
    quintptr cmd,
    int ubufIndex) {
  return QSSGEffectSceneCacheKey::generateHashCode(
      *shaderPathKey,
      cmd,
      ubufIndex);
}

//  void QSSGEffectSceneCacheKey::updateHashCode()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGEffectSceneCacheKey14updateHashCodeEv(
    QSSGEffectSceneCacheKey *self) {
  self->updateHashCode();
}

//  bool QSSGEffectSceneCacheKey::operator==(const QSSGEffectSceneCacheKey
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGEffectSceneCacheKeyeqERKS_(
    const QSSGEffectSceneCacheKey *self,
    const QSSGEffectSceneCacheKey *other) {
  return self->operator==(*other);
}

//  QSSGEffectSceneCacheKey::~QSSGEffectSceneCacheKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGEffectSceneCacheKeyD1Ev(QSSGEffectSceneCacheKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGEffectSceneCacheKey::QSSGEffectSceneCacheKey()
extern "C" Q_DECL_EXPORT
QSSGEffectSceneCacheKey *ritual_ZN23QSSGEffectSceneCacheKeyC1Ev() {
  return new QSSGEffectSceneCacheKey();
}

//  QSSGEffectSceneCacheKey::QSSGEffectSceneCacheKey(const
//      QSSGEffectSceneCacheKey &other)
extern "C" Q_DECL_EXPORT
QSSGEffectSceneCacheKey *ritual_ZN23QSSGEffectSceneCacheKeyC1ERKS_(
    const QSSGEffectSceneCacheKey *other) {
  return new QSSGEffectSceneCacheKey(*other);
}

//  reads the data member QByteArray QSSGEffectSceneCacheKey::m_shaderPathKey
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QSSGEffectSceneCacheKey15m_shaderPathKey(
    QSSGEffectSceneCacheKey *self) {
  return &self->m_shaderPathKey;
}

//  writes the data member QByteArray
//      QSSGEffectSceneCacheKey::m_shaderPathKey
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGEffectSceneCacheKey15m_shaderPathKey(
    QSSGEffectSceneCacheKey *self,
    const QByteArray *value) {
  self->m_shaderPathKey = *value;
}

//  reads the data member quintptr QSSGEffectSceneCacheKey::m_cmd
extern "C" Q_DECL_EXPORT
quintptr ritual_get_23QSSGEffectSceneCacheKey5m_cmd(
    QSSGEffectSceneCacheKey *self) {
  return self->m_cmd;
}

//  writes the data member quintptr QSSGEffectSceneCacheKey::m_cmd
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGEffectSceneCacheKey5m_cmd(
    QSSGEffectSceneCacheKey *self,
    quintptr value) {
  self->m_cmd = value;
}

//  reads the data member int QSSGEffectSceneCacheKey::m_ubufIndex
extern "C" Q_DECL_EXPORT
int ritual_get_23QSSGEffectSceneCacheKey11m_ubufIndex(
    QSSGEffectSceneCacheKey *self) {
  return self->m_ubufIndex;
}

//  writes the data member int QSSGEffectSceneCacheKey::m_ubufIndex
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGEffectSceneCacheKey11m_ubufIndex(
    QSSGEffectSceneCacheKey *self,
    int value) {
  self->m_ubufIndex = value;
}

//  reads the data member size_t QSSGEffectSceneCacheKey::m_hashCode
extern "C" Q_DECL_EXPORT
size_t ritual_get_23QSSGEffectSceneCacheKey10m_hashCode(
    QSSGEffectSceneCacheKey *self) {
  return self->m_hashCode;
}

//  writes the data member size_t QSSGEffectSceneCacheKey::m_hashCode
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGEffectSceneCacheKey10m_hashCode(
    QSSGEffectSceneCacheKey *self,
    size_t value) {
  self->m_hashCode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGEffectSceneCacheKey, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGEffectSceneCacheKey() {
  return new QMetaType(QMetaType::fromType<QSSGEffectSceneCacheKey>());
}
