//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiShaderStage, a shader with the stage of a pipeline it is for.
//  Qt declares it in 'rhi/qrhi.h' and takes its objects in
//  'QRhiGraphicsPipeline::setShaderStages'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiShaderStage::QRhiShaderStage()
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_cute_rhi_shader_stage_new() {
  return new QRhiShaderStage();
}

//  QRhiShaderStage::QRhiShaderStage(Type type, const QShader &shader,
//      QShader::Variant v)
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_cute_rhi_shader_stage_new_of(
    int type,
    const QShader *shader,
    int v) {
  return new QRhiShaderStage(
      static_cast<QRhiShaderStage::Type>(type), *shader,
      static_cast<QShader::Variant>(v));
}

//  QRhiShaderStage::QRhiShaderStage(const QRhiShaderStage &other), which
//      the compiler writes
extern "C" Q_DECL_EXPORT
QRhiShaderStage *ritual_cute_rhi_shader_stage_copy(
    const QRhiShaderStage *other) {
  return new QRhiShaderStage(*other);
}

//  QRhiShaderStage::~QRhiShaderStage(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_shader_stage_drop(QRhiShaderStage *self) {
  delete self;
}

//  Type QRhiShaderStage::type() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_shader_stage_type(const QRhiShaderStage *self) {
  return static_cast<int>(self->type());
}

//  void QRhiShaderStage::setType(Type t)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_shader_stage_set_type(QRhiShaderStage *self, int t) {
  self->setType(static_cast<QRhiShaderStage::Type>(t));
}

//  QShader QRhiShaderStage::shader() const
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_rhi_shader_stage_shader(const QRhiShaderStage *self) {
  return new QShader(self->shader());
}

//  void QRhiShaderStage::setShader(const QShader &s)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_shader_stage_set_shader(
    QRhiShaderStage *self,
    const QShader *s) {
  self->setShader(*s);
}

//  QShader::Variant QRhiShaderStage::shaderVariant() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_shader_stage_shader_variant(
    const QRhiShaderStage *self) {
  return static_cast<int>(self->shaderVariant());
}

//  void QRhiShaderStage::setShaderVariant(QShader::Variant v)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_shader_stage_set_shader_variant(
    QRhiShaderStage *self,
    int v) {
  self->setShaderVariant(static_cast<QShader::Variant>(v));
}

//  bool operator==(const QRhiShaderStage &a, const QRhiShaderStage &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_shader_stage_equal(
    const QRhiShaderStage *a,
    const QRhiShaderStage *b) {
  return *a == *b;
}
