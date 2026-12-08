//  Written by dev_tooling.RitualGenerator from the records of
//  QtShaderTools/6.12.0/QtShaderTools/rhi/qshaderbaker.h, Qt 6.12.0. Changes
//  made here are lost, save ritual_cute_shader_baker_set_generated_shaders,
//  written by hand on 2026-12-07 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtCore/private/qglobal_p.h>
#include <QtShaderTools/QtShaderTools>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtShaderTools/rhi/qshaderbaker.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShaderBaker::QShaderBaker()
extern "C" Q_DECL_EXPORT
QShaderBaker *ritual_ZN12QShaderBakerC1Ev() {
  return new QShaderBaker();
}

//  QShaderBaker::~QShaderBaker()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBakerD1Ev(QShaderBaker *self) {
  delete self;
}

//  void QShaderBaker::setSourceFileName(const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker17setSourceFileNameERK7QString(
    QShaderBaker *self,
    const QString *fileName) {
  self->setSourceFileName(*fileName);
}

//  void QShaderBaker::setSourceFileName(const QString &fileName,
//      QShader::Stage stage)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker17setSourceFileNameERK7QStringN7QShader5StageE(
    QShaderBaker *self,
    const QString *fileName,
    QShader::Stage stage) {
  self->setSourceFileName(*fileName, stage);
}

//  void QShaderBaker::setSourceDevice(QIODevice *device, QShader::Stage
//      stage, const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker15setSourceDeviceEP9QIODeviceN7QShader5StageERK7QString(
    QShaderBaker *self,
    QIODevice *device,
    QShader::Stage stage,
    const QString *fileName) {
  self->setSourceDevice(device, stage, *fileName);
}

//  void QShaderBaker::setSourceString(const QByteArray &sourceString,
//      QShader::Stage stage, const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker15setSourceStringERK10QByteArrayN7QShader5StageERK7QString(
    QShaderBaker *self,
    const QByteArray *sourceString,
    QShader::Stage stage,
    const QString *fileName) {
  self->setSourceString(*sourceString, stage, *fileName);
}

//  void QShaderBaker::setGeneratedShaders(const QList<GeneratedShader> &v)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker19setGeneratedShadersERK5QListISt4pairIN7QShader6SourceE14QShaderVersionEE(
    QShaderBaker *self,
    const QList<QShaderBaker::GeneratedShader> *v) {
  self->setGeneratedShaders(*v);
}

//  void QShaderBaker::setGeneratedShaderVariants(const
//      QList<QShader::Variant> &v)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker26setGeneratedShaderVariantsERK5QListIN7QShader7VariantEE(
    QShaderBaker *self,
    const QList<QShader::Variant> *v) {
  self->setGeneratedShaderVariants(*v);
}

//  void QShaderBaker::setPreamble(const QByteArray &preamble)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker11setPreambleERK10QByteArray(
    QShaderBaker *self,
    const QByteArray *preamble) {
  self->setPreamble(*preamble);
}

//  void QShaderBaker::setBatchableVertexShaderExtraInputLocation(int
//      location)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker42setBatchableVertexShaderExtraInputLocationEi(
    QShaderBaker *self,
    int location) {
  self->setBatchableVertexShaderExtraInputLocation(location);
}

//  void QShaderBaker::setPerTargetCompilation(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker23setPerTargetCompilationEb(
    QShaderBaker *self,
    bool enable) {
  self->setPerTargetCompilation(enable);
}

//  void QShaderBaker::setBreakOnShaderTranslationError(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker32setBreakOnShaderTranslationErrorEb(
    QShaderBaker *self,
    bool enable) {
  self->setBreakOnShaderTranslationError(enable);
}

//  void
//      QShaderBaker::setTessellationMode(QShaderDescription::TessellationMod
//      e mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker19setTessellationModeEN18QShaderDescription16TessellationModeE(
    QShaderBaker *self,
    QShaderDescription::TessellationMode mode) {
  self->setTessellationMode(mode);
}

//  void QShaderBaker::setTessellationOutputVertexCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker32setTessellationOutputVertexCountEi(
    QShaderBaker *self,
    int count) {
  self->setTessellationOutputVertexCount(count);
}

//  void QShaderBaker::setMultiViewCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker17setMultiViewCountEi(
    QShaderBaker *self,
    int count) {
  self->setMultiViewCount(count);
}

//  void QShaderBaker::setSpirvOptions(SpirvOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker15setSpirvOptionsE6QFlagsINS_11SpirvOptionEE(
    QShaderBaker *self,
    int options) {
  self->setSpirvOptions(QFlags<QShaderBaker::SpirvOption>::fromInt(options));
}

//  void QShaderBaker::setGlslOptions(GlslOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QShaderBaker14setGlslOptionsE6QFlagsINS_10GlslOptionEE(
    QShaderBaker *self,
    int options) {
  self->setGlslOptions(QFlags<QShaderBaker::GlslOption>::fromInt(options));
}

//  QShader QShaderBaker::bake()
extern "C" Q_DECL_EXPORT
QShader *ritual_ZN12QShaderBaker4bakeEv(QShaderBaker *self) {
  return new QShader(self->bake());
}

//  QString QShaderBaker::errorMessage() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QShaderBaker12errorMessageEv(const QShaderBaker *self) {
  return new QString(self->errorMessage());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QShaderBakerPrivate * QShaderBaker::d
extern "C" Q_DECL_EXPORT
QShaderBakerPrivate *ritual_get_12QShaderBaker1d(QShaderBaker *self) {
  return self->d;
}

//  writes the data member QShaderBakerPrivate * QShaderBaker::d
extern "C" Q_DECL_EXPORT
void ritual_set_12QShaderBaker1d(
    QShaderBaker *self,
    QShaderBakerPrivate *value) {
  self->d = value;
}

//  void QShaderBaker::setGeneratedShaders(const QList<GeneratedShader> &v),
//  with the pairs as two lists of the same length. Written by hand on
//  2026-12-07: a GeneratedShader is a std::pair<QShader::Source,
//  QShaderVersion>, and a list of std::pair has no cute class. So Python
//  hands over the sources, each the number of its member, and the versions
//  apart, in their order, and Qt's list of pairs is made of them here.
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_baker_set_generated_shaders(
    QShaderBaker *self,
    const QList<int> *sources,
    const QList<QShaderVersion> *versions) {
  QList<QShaderBaker::GeneratedShader> shaders;
  shaders.reserve(sources->size());
  for (qsizetype i = 0; i < sources->size(); ++i)
    shaders.append(QShaderBaker::GeneratedShader(
        static_cast<QShader::Source>(sources->at(i)), versions->at(i)));
  self->setGeneratedShaders(shaders);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShaderBaker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderBaker() {
  return new QMetaType(QMetaType::fromType<QShaderBaker>());
}
