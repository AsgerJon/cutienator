//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiShaderResourceBinding, one thing a shader reads or writes (a
//  buffer of numbers, a texture with its sampler) at one binding point.
//  Qt declares it in 'rhi/qrhi.h' and takes its objects in
//  'QRhiShaderResourceBindings::setBindings'. The dev tooling writes no
//  ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>
#include <QtCore/qvarlengtharray.h>
#include <iterator>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiShaderResourceBinding::QRhiShaderResourceBinding()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_new() {
  return new QRhiShaderResourceBinding();
}

//  QRhiShaderResourceBinding::QRhiShaderResourceBinding(const
//      QRhiShaderResourceBinding &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_copy(
    const QRhiShaderResourceBinding *other) {
  return new QRhiShaderResourceBinding(*other);
}

//  QRhiShaderResourceBinding::~QRhiShaderResourceBinding(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_binding_drop(QRhiShaderResourceBinding *self) {
  delete self;
}

//  bool QRhiShaderResourceBinding::isLayoutCompatible(const
//      QRhiShaderResourceBinding &other) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_binding_is_layout_compatible(
    const QRhiShaderResourceBinding *self,
    const QRhiShaderResourceBinding *other) {
  return self->isLayoutCompatible(*other);
}

//  bool operator==(const QRhiShaderResourceBinding &a, const
//      QRhiShaderResourceBinding &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_binding_equal(
    const QRhiShaderResourceBinding *a,
    const QRhiShaderResourceBinding *b) {
  return *a == *b;
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags
//      stage, QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_uniform_buffer(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::uniformBuffer(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::uniformBuffer(int binding, StageFlags
//      stage, QRhiBuffer *buf, quint32 offset, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_uniform_buffer_range(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::uniformBuffer(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf, offset, size));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(int
//      binding, StageFlags stage, QRhiBuffer *buf, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_uniform_buffer_dynamic(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::uniformBufferWithDynamicOffset(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf, size));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::sampledTexture(int binding, StageFlags
//      stage, QRhiTexture *tex, QRhiSampler *sampler)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_sampled_texture(
    int binding,
    int stage,
    QRhiTexture *tex,
    QRhiSampler *sampler) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::sampledTexture(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          tex, sampler));
}

//  static QRhiShaderResourceBinding QRhiShaderResourceBinding::texture(int
//      binding, StageFlags stage, QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_texture(
    int binding,
    int stage,
    QRhiTexture *tex) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::texture(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          tex));
}

//  static QRhiShaderResourceBinding QRhiShaderResourceBinding::sampler(int
//      binding, StageFlags stage, QRhiSampler *sampler)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_sampler(
    int binding,
    int stage,
    QRhiSampler *sampler) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::sampler(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          sampler));
}

//  static QRhiShaderResourceBinding QRhiShaderResourceBinding::imageLoad(int
//      binding, StageFlags stage, QRhiTexture *tex, int level)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_image_load(
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::imageLoad(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          tex, level));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::imageStore(int binding, StageFlags stage,
//      QRhiTexture *tex, int level)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_image_store(
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::imageStore(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          tex, level));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::imageLoadStore(int binding, StageFlags
//      stage, QRhiTexture *tex, int level)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_image_load_store(
    int binding,
    int stage,
    QRhiTexture *tex,
    int level) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::imageLoadStore(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          tex, level));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags stage,
//      QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_buffer_load(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoad(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::bufferLoad(int binding, StageFlags stage,
//      QRhiBuffer *buf, quint32 offset, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_buffer_load_range(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoad(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf, offset, size));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::bufferStore(int binding, StageFlags stage,
//      QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_buffer_store(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferStore(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::bufferStore(int binding, StageFlags stage,
//      QRhiBuffer *buf, quint32 offset, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_buffer_store_range(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferStore(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf, offset, size));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags
//      stage, QRhiBuffer *buf)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_buffer_load_store(
    int binding,
    int stage,
    QRhiBuffer *buf) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoadStore(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::bufferLoadStore(int binding, StageFlags
//      stage, QRhiBuffer *buf, quint32 offset, quint32 size)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_buffer_load_store_range(
    int binding,
    int stage,
    QRhiBuffer *buf,
    quint32 offset,
    quint32 size) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::bufferLoadStore(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          buf, offset, size));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::sampledTextures(int binding, StageFlags
//      stage, int count, const TextureAndSampler *texSamplers)
//  Python hands the addresses of 'count' textures in one array and
//  those of their samplers in another; here the two become Qt's array
//  of pairs, which Qt copies. Qt takes 16 pairs at most; Python has
//  made sure of 'count'.
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_sampled_textures(
    int binding,
    int stage,
    int count,
    QRhiTexture *const *textures,
    QRhiSampler *const *samplers) {
  QRhiShaderResourceBinding::TextureAndSampler pairs[16];
  for (int i = 0; i < count; ++i)
    pairs[i] = { textures[i], samplers[i] };
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::sampledTextures(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          count, pairs));
}

//  static QRhiShaderResourceBinding
//      QRhiShaderResourceBinding::textures(int binding, StageFlags stage,
//      int count, QRhiTexture **tex)
//  Python hands the addresses of 'count' textures in an array, which Qt
//  copies. Qt takes 16 at most; Python has made sure of 'count'.
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding *ritual_cute_rhi_binding_textures(
    int binding,
    int stage,
    int count,
    QRhiTexture **tex) {
  return new QRhiShaderResourceBinding(
      QRhiShaderResourceBinding::textures(
          binding,
          QRhiShaderResourceBinding::StageFlags::fromInt(stage),
          count, tex));
}

//  template<typename Output> static void
//      QRhiShaderResourceBinding::serializeLayoutDescription(const
//      QRhiShaderResourceBinding *first, const QRhiShaderResourceBinding
//      *last, Output dst)
//  Python hands the addresses of 'count' bindings in an array. Qt reads
//  bindings that lie one after the other, so a copy of each goes into
//  such a row first. Qt writes four numbers for each into the new list,
//  which Python owns.
extern "C" Q_DECL_EXPORT
QList<quint32> *ritual_cute_rhi_binding_serialize_layout_description(
    const QRhiShaderResourceBinding *const *list,
    int count) {
  QVarLengthArray<QRhiShaderResourceBinding, 12> bindings;
  bindings.reserve(count);
  for (int i = 0; i < count; ++i)
    bindings.append(*list[i]);
  QList<quint32> *numbers = new QList<quint32>();
  numbers->reserve(qsizetype(count)
      * QRhiShaderResourceBinding::LAYOUT_DESC_ENTRIES_PER_BINDING);
  QRhiShaderResourceBinding::serializeLayoutDescription(
      bindings.cbegin(), bindings.cend(), std::back_inserter(*numbers));
  return numbers;
}

//  the QMetaType of QRhiShaderResourceBinding,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderResourceBinding() {
  return new QMetaType(QMetaType::fromType<QRhiShaderResourceBinding>());
}

