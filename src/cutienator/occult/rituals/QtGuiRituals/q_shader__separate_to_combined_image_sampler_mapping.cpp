//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShader::SeparateToCombinedImageSamplerMapping, a struct Qt writes
//  inside QShader: for one form of a shader in a language that has no
//  separate textures and samplers (as OpenGL's), the name of the one
//  sampler the form holds, and the bindings of the texture and of the
//  sampler it stands for in the shader's source. Qt declares it in
//  'rhi/qshader.h' and gives its objects in
//  'QShader::separateToCombinedImageSamplerMappingList'. It has data
//  members alone, each read and written by rituals of its own; the member
//  that is a class of Qt is read in place. The last five are those of
//  'QList<QShader::SeparateToCombinedImageSamplerMapping>', the list of
//  them. The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qshader.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>

//  QShader::SeparateToCombinedImageSamplerMapping::
//      SeparateToCombinedImageSamplerMapping(), which the compiler writes.
//      Qt's declaration sets neither number: the '()' here makes both 0.
extern "C" Q_DECL_EXPORT
QShader::SeparateToCombinedImageSamplerMapping *
ritual_cute_shader_sampler_mapping_new() {
  return new QShader::SeparateToCombinedImageSamplerMapping();
}

//  QShader::SeparateToCombinedImageSamplerMapping::
//      SeparateToCombinedImageSamplerMapping(const
//      QShader::SeparateToCombinedImageSamplerMapping &other), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
QShader::SeparateToCombinedImageSamplerMapping *
ritual_cute_shader_sampler_mapping_copy(
    const QShader::SeparateToCombinedImageSamplerMapping *other) {
  return new QShader::SeparateToCombinedImageSamplerMapping(*other);
}

//  QShader::SeparateToCombinedImageSamplerMapping::
//      ~SeparateToCombinedImageSamplerMapping(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_sampler_mapping_drop(
    QShader::SeparateToCombinedImageSamplerMapping *self) {
  delete self;
}

//  reads the data member QByteArray
//      QShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_sampler_mapping_combined_sampler_name(
    QShader::SeparateToCombinedImageSamplerMapping *self) {
  return &self->combinedSamplerName;
}

//  writes the data member QByteArray
//      QShader::SeparateToCombinedImageSamplerMapping::combinedSamplerName
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_sampler_mapping_set_combined_sampler_name(
    QShader::SeparateToCombinedImageSamplerMapping *self,
    const QByteArray *value) {
  self->combinedSamplerName = *value;
}

//  reads the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::textureBinding
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_sampler_mapping_texture_binding(
    const QShader::SeparateToCombinedImageSamplerMapping *self) {
  return self->textureBinding;
}

//  writes the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::textureBinding
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_sampler_mapping_set_texture_binding(
    QShader::SeparateToCombinedImageSamplerMapping *self,
    int value) {
  self->textureBinding = value;
}

//  reads the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_sampler_mapping_sampler_binding(
    const QShader::SeparateToCombinedImageSamplerMapping *self) {
  return self->samplerBinding;
}

//  writes the data member int
//      QShader::SeparateToCombinedImageSamplerMapping::samplerBinding
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_sampler_mapping_set_sampler_binding(
    QShader::SeparateToCombinedImageSamplerMapping *self,
    int value) {
  self->samplerBinding = value;
}

//  QList<QShader::SeparateToCombinedImageSamplerMapping>::QList()
extern "C" Q_DECL_EXPORT
QList<QShader::SeparateToCombinedImageSamplerMapping> *
ritual_cute_shader_sampler_mapping_list_make() {
  return new QList<QShader::SeparateToCombinedImageSamplerMapping>();
}

//  the QMetaType of QList<QShader::SeparateToCombinedImageSamplerMapping>,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_sampler_mapping_list_meta_type() {
  return new QMetaType(QMetaType::fromType<
      QList<QShader::SeparateToCombinedImageSamplerMapping>>());
}

//  the QMetaSequence of
//      QList<QShader::SeparateToCombinedImageSamplerMapping>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_sampler_mapping_list_meta_sequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<
      QList<QShader::SeparateToCombinedImageSamplerMapping>>());
}

//  void QList<QShader::SeparateToCombinedImageSamplerMapping>::append(
//      const QShader::SeparateToCombinedImageSamplerMapping &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_sampler_mapping_list_add(
    QList<QShader::SeparateToCombinedImageSamplerMapping> *self,
    const QShader::SeparateToCombinedImageSamplerMapping *element) {
  self->append(*element);
}

//  qsizetype QList<QShader::SeparateToCombinedImageSamplerMapping>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_sampler_mapping_list_size(
    const QList<QShader::SeparateToCombinedImageSamplerMapping> *self) {
  return self->size();
}

//  const QShader::SeparateToCombinedImageSamplerMapping
//      &QList<QShader::SeparateToCombinedImageSamplerMapping>::at(
//      qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShader::SeparateToCombinedImageSamplerMapping *
ritual_cute_shader_sampler_mapping_list_at(
    const QList<QShader::SeparateToCombinedImageSamplerMapping> *self,
    long long index) {
  return new QShader::SeparateToCombinedImageSamplerMapping(
      self->at(index));
}

//  QList<QShader::SeparateToCombinedImageSamplerMapping>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_sampler_mapping_list_drop(
    QList<QShader::SeparateToCombinedImageSamplerMapping> *self) {
  delete self;
}
