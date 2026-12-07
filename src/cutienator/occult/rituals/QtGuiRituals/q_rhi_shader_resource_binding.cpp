//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06:
//  ritual_cute_rhi_serialize_layout_description.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShaderResourceBinding::QRhiShaderResourceBinding()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBindingC1Ev() {
  return new QRhiShaderResourceBinding();
}

//  bool QRhiShaderResourceBinding::isLayoutCompatible(const
//      QRhiShaderResourceBinding &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QRhiShaderResourceBinding18isLayoutCompatibleERKS_(
    const QRhiShaderResourceBinding *self,
    const QRhiShaderResourceBinding *other) {
  return self->isLayoutCompatible(*other);
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::uniformBuffer(int
//      binding, StageFlags stage, QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding13uniformBufferEi6QFlagsINS_9StageFlagEEP10QRhiBuffer(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::uniformBuffer(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::uniformBuffer(int
//      binding, StageFlags stage, QRhiBuffer *buf, quint32 offset, quint32
//      size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding13uniformBufferEi6QFlagsINS_9StageFlagEEP10QRhiBufferjj(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::uniformBuffer(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf,
          offset,
          size));
}

//  QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(int
//      binding, StageFlags stage, QRhiBuffer *buf, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding30uniformBufferWithDynamicOffsetEi6QFlagsINS_9StageFlagEEP10QRhiBufferj(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf,
          size));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::sampledTexture(int
//      binding, StageFlags stage, QRhiTexture *tex, QRhiSampler *sampler)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding14sampledTextureEi6QFlagsINS_9StageFlagEEP11QRhiTextureP11QRhiSampler(
    int binding,
    int stage,
    QRhiTexture *tex,
    QRhiSampler *sampler) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::sampledTexture(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          tex,
          sampler));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::sampledTextures(int
//      binding, StageFlags stage, int count, const TextureAndSampler
//      *texSamplers)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding15sampledTexturesEi6QFlagsINS_9StageFlagEEiPKNS_17TextureAndSamplerE(
    int binding,
    int stage,
    int count,
    const QRhiShaderResourceBinding::TextureAndSampler *texSamplers) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::sampledTextures(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          count,
          texSamplers));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::texture(int binding,
//      StageFlags stage, QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding7textureEi6QFlagsINS_9StageFlagEEP11QRhiTexture(
    int binding,
    int stage,
    QRhiTexture *tex) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::texture(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          tex));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::textures(int
//      binding, StageFlags stage, int count, QRhiTexture **tex)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding8texturesEi6QFlagsINS_9StageFlagEEiPP11QRhiTexture(
    int binding,
    int stage,
    int count,
    QRhiTexture **tex) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::textures(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          count,
          tex));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::sampler(int binding,
//      StageFlags stage, QRhiSampler *sampler)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding7samplerEi6QFlagsINS_9StageFlagEEP11QRhiSampler(
    int binding,
    int stage,
    QRhiSampler *sampler) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::sampler(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          sampler));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::imageLoad(int
//      binding, StageFlags stage, QRhiTexture *tex, int level)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding9imageLoadEi6QFlagsINS_9StageFlagEEP11QRhiTexturei(
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::imageLoad(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          tex,
          level));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::imageStore(int
//      binding, StageFlags stage, QRhiTexture *tex, int level)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding10imageStoreEi6QFlagsINS_9StageFlagEEP11QRhiTexturei(
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::imageStore(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          tex,
          level));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::imageLoadStore(int
//      binding, StageFlags stage, QRhiTexture *tex, int level)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding14imageLoadStoreEi6QFlagsINS_9StageFlagEEP11QRhiTexturei(
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::imageLoadStore(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          tex,
          level));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferLoad(int
//      binding, StageFlags stage, QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding10bufferLoadEi6QFlagsINS_9StageFlagEEP10QRhiBuffer(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoad(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferLoad(int
//      binding, StageFlags stage, QRhiBuffer *buf, quint32 offset, quint32
//      size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding10bufferLoadEi6QFlagsINS_9StageFlagEEP10QRhiBufferjj(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoad(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf,
          offset,
          size));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferStore(int
//      binding, StageFlags stage, QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding11bufferStoreEi6QFlagsINS_9StageFlagEEP10QRhiBuffer(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferStore(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferStore(int
//      binding, StageFlags stage, QRhiBuffer *buf, quint32 offset, quint32
//      size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding11bufferStoreEi6QFlagsINS_9StageFlagEEP10QRhiBufferjj(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferStore(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf,
          offset,
          size));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferLoadStore(int
//      binding, StageFlags stage, QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding15bufferLoadStoreEi6QFlagsINS_9StageFlagEEP10QRhiBuffer(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoadStore(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf));
}

//  QRhiShaderResourceBinding QRhiShaderResourceBinding::bufferLoadStore(int
//      binding, StageFlags stage, QRhiBuffer *buf, quint32 offset, quint32
//      size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBinding15bufferLoadStoreEi6QFlagsINS_9StageFlagEEP10QRhiBufferjj(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoadStore(
          binding,
          QFlags<QRhiShaderResourceBinding::StageFlag>::fromInt(stage),
          buf,
          offset,
          size));
}

//  QRhiShaderResourceBinding::~QRhiShaderResourceBinding()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRhiShaderResourceBindingD1Ev(
    QRhiShaderResourceBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShaderResourceBinding::QRhiShaderResourceBinding(const
//      QRhiShaderResourceBinding &other)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_ZN25QRhiShaderResourceBindingC1ERKS_(
    const QRhiShaderResourceBinding *other) {
  return new QRhiShaderResourceBinding(*other);
}

//  reads the data member Data QRhiShaderResourceBinding::d
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data *ritual_get_25QRhiShaderResourceBinding1d(
    QRhiShaderResourceBinding *self) {
  return &self->d;
}

//  writes the data member Data QRhiShaderResourceBinding::d
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding1d(
    QRhiShaderResourceBinding *self,
    const QRhiShaderResourceBinding::Data *value) {
  self->d = *value;
}

//  QRhiShaderResourceBinding::serializeLayoutDescription<Output>(first,
//  last, dst), written by hand on 2026-12-06. Python hands the addresses of
//  the objects of one iterable and their count; Qt's template runs over
//  copies made here and writes its numbers, through a std::back_inserter
//  as 'Output', into a new QList<quint32>, which Python owns.
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_cute_rhi_serialize_layout_description(
    const QRhiShaderResourceBinding *const *items,
    qsizetype count) {
  QVarLengthArray<QRhiShaderResourceBinding, 8> copies;
  for (qsizetype i = 0; i < count; ++i)
    copies.append(*items[i]);
  QList<quint32> written;
  written.reserve(
      count * QRhiShaderResourceBinding::LAYOUT_DESC_ENTRIES_PER_BINDING);
  QRhiShaderResourceBinding::serializeLayoutDescription(
      copies.cbegin(), copies.cend(), std::back_inserter(written));
  return new QList<quint32>(std::move(written));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiShaderResourceBinding, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderResourceBinding() {
  return new QMetaType(QMetaType::fromType<QRhiShaderResourceBinding>());
}
