//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiShaderResourceBinding, one thing a shader reads or writes (a
//  buffer of numbers, a texture with its sampler) at one binding point.
//  Qt declares it in 'rhi/qrhi.h' and takes its objects in
//  'QRhiShaderResourceBindings::setBindings'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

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
