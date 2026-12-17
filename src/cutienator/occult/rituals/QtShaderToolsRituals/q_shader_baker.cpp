//  Written by hand on 2026-12-17, on his order of 2026-12-14: the rituals of
//  QShaderBaker, which makes a QShader of the source of a shader while the
//  program runs. Qt declares it in 'rhi/qshaderbaker.h', beside QRhi. The
//  dev tooling writes no ritual file for a class of that folder.
#include <QtShaderTools/rhi/qshaderbaker.h>
#include <QtCore/QIODevice>
#include <QtCore/QList>
#include <QtCore/QString>

//  QShaderBaker::QShaderBaker()
extern "C" Q_DECL_EXPORT
QShaderBaker *ritual_cute_shader_baker_new() {
  return new QShaderBaker();
}

//  QShaderBaker::~QShaderBaker()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_drop(QShaderBaker *self) {
  delete self;
}

//  void QShaderBaker::setSourceFileName(const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_source_file_name(
    QShaderBaker *self,
    const QString *fileName) {
  self->setSourceFileName(*fileName);
}

//  void QShaderBaker::setSourceFileName(const QString &fileName,
//      QShader::Stage stage)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_source_file_name_of(
    QShaderBaker *self,
    const QString *fileName,
    int stage) {
  self->setSourceFileName(*fileName, static_cast<QShader::Stage>(stage));
}

//  void QShaderBaker::setSourceDevice(QIODevice *device, QShader::Stage
//      stage, const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_source_device(
    QShaderBaker *self,
    QIODevice *device,
    int stage,
    const QString *fileName) {
  self->setSourceDevice(
      device, static_cast<QShader::Stage>(stage), *fileName);
}

//  void QShaderBaker::setSourceString(const QByteArray &sourceString,
//      QShader::Stage stage, const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_source_string(
    QShaderBaker *self,
    const QByteArray *sourceString,
    int stage,
    const QString *fileName) {
  self->setSourceString(
      *sourceString, static_cast<QShader::Stage>(stage), *fileName);
}

//  void QShaderBaker::setGeneratedShaders(const QList<GeneratedShader> &v)
//  Three numbers for each: the language, the version and its flags.
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_generated_shaders(
    QShaderBaker *self,
    const QList<int> *numbers) {
  QList<QShaderBaker::GeneratedShader> asked;
  for (qsizetype i = 0; i + 2 < numbers->size(); i += 3)
    asked.append(QShaderBaker::GeneratedShader(
        static_cast<QShader::Source>(numbers->at(i)),
        QShaderVersion(
            numbers->at(i + 1),
            QShaderVersion::Flags::fromInt(numbers->at(i + 2)))));
  self->setGeneratedShaders(asked);
}

//  void QShaderBaker::setGeneratedShaderVariants(const
//      QList<QShader::Variant> &v)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_generated_shader_variants(
    QShaderBaker *self,
    const QList<int> *numbers) {
  QList<QShader::Variant> asked;
  for (int number : *numbers)
    asked.append(static_cast<QShader::Variant>(number));
  self->setGeneratedShaderVariants(asked);
}

//  void QShaderBaker::setPreamble(const QByteArray &preamble)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_preamble(
    QShaderBaker *self,
    const QByteArray *preamble) {
  self->setPreamble(*preamble);
}

//  void QShaderBaker::setBatchableVertexShaderExtraInputLocation(int
//      location)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_batchable_location(
    QShaderBaker *self,
    int location) {
  self->setBatchableVertexShaderExtraInputLocation(location);
}

//  void QShaderBaker::setPerTargetCompilation(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_per_target(
    QShaderBaker *self,
    bool enable) {
  self->setPerTargetCompilation(enable);
}

//  void QShaderBaker::setBreakOnShaderTranslationError(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_break_on_error(
    QShaderBaker *self,
    bool enable) {
  self->setBreakOnShaderTranslationError(enable);
}

//  void QShaderBaker::setTessellationMode(
//      QShaderDescription::TessellationMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_tessellation_mode(
    QShaderBaker *self,
    int mode) {
  self->setTessellationMode(
      static_cast<QShaderDescription::TessellationMode>(mode));
}

//  void QShaderBaker::setTessellationOutputVertexCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_tessellation_count(
    QShaderBaker *self,
    int count) {
  self->setTessellationOutputVertexCount(count);
}

//  void QShaderBaker::setMultiViewCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_multi_view_count(
    QShaderBaker *self,
    int count) {
  self->setMultiViewCount(count);
}

//  void QShaderBaker::setSpirvOptions(SpirvOptions options)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_spirv_options(
    QShaderBaker *self,
    int options) {
  self->setSpirvOptions(QShaderBaker::SpirvOptions::fromInt(options));
}

//  void QShaderBaker::setGlslOptions(GlslOptions options)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_glsl_options(
    QShaderBaker *self,
    int options) {
  self->setGlslOptions(QShaderBaker::GlslOptions::fromInt(options));
}

//  QShader QShaderBaker::bake()
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_shader_baker_bake(QShaderBaker *self) {
  return new QShader(self->bake());
}

//  QString QShaderBaker::errorMessage() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_shader_baker_error_message(const QShaderBaker *self) {
  return new QString(self->errorMessage());
}
