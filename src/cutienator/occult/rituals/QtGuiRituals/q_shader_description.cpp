//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShaderDescription, which says what a shader reads and writes: its inputs
//  and outputs, its blocks of uniforms, its samplers and images. Qt declares
//  it in 'rhi/qshaderdescription.h' and gives and takes its objects in
//  'QShader::description' and 'QShader::setDescription'. Each of the six
//  structs Qt writes inside the class has a ritual file of its own,
//  'q_shader_description__*.cpp', with the rituals of the list of them. The
//  dev tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshaderdescription.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qlist.h>
#include <array>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QShaderDescription::QShaderDescription()
extern "C" Q_DECL_EXPORT
QShaderDescription *ritual_cute_shader_description_new() {
  return new QShaderDescription();
}

//  QShaderDescription::QShaderDescription(const QShaderDescription &other)
extern "C" Q_DECL_EXPORT
QShaderDescription *ritual_cute_shader_description_copy(
    const QShaderDescription *other) {
  return new QShaderDescription(*other);
}

//  QShaderDescription::~QShaderDescription()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_description_drop(QShaderDescription *self) {
  delete self;
}

//  void QShaderDescription::detach()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_description_detach(QShaderDescription *self) {
  self->detach();
}

//  bool QShaderDescription::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_description_is_valid(
    const QShaderDescription *self) {
  return self->isValid();
}

//  void QShaderDescription::serialize(QDataStream *stream, int version)
//      const
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_description_serialize(
    const QShaderDescription *self,
    QDataStream *stream,
    int version) {
  self->serialize(stream, version);
}

//  QByteArray QShaderDescription::toJson() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_description_to_json(
    const QShaderDescription *self) {
  return new QByteArray(self->toJson());
}

//  static QShaderDescription QShaderDescription::deserialize(QDataStream
//      *stream, int version)
extern "C" Q_DECL_EXPORT
QShaderDescription *ritual_cute_shader_description_deserialize(
    QDataStream *stream,
    int version) {
  return new QShaderDescription(
      QShaderDescription::deserialize(stream, version));
}

//  QList<QShaderDescription::InOutVariable>
//      QShaderDescription::inputVariables() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *
ritual_cute_shader_description_input_variables(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::InOutVariable>(
      self->inputVariables());
}

//  QList<QShaderDescription::InOutVariable>
//      QShaderDescription::outputVariables() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *
ritual_cute_shader_description_output_variables(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::InOutVariable>(
      self->outputVariables());
}

//  QList<QShaderDescription::UniformBlock>
//      QShaderDescription::uniformBlocks() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::UniformBlock> *
ritual_cute_shader_description_uniform_blocks(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::UniformBlock>(
      self->uniformBlocks());
}

//  QList<QShaderDescription::PushConstantBlock>
//      QShaderDescription::pushConstantBlocks() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::PushConstantBlock> *
ritual_cute_shader_description_push_constant_blocks(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::PushConstantBlock>(
      self->pushConstantBlocks());
}

//  QList<QShaderDescription::StorageBlock>
//      QShaderDescription::storageBlocks() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::StorageBlock> *
ritual_cute_shader_description_storage_blocks(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::StorageBlock>(
      self->storageBlocks());
}

//  QList<QShaderDescription::InOutVariable>
//      QShaderDescription::combinedImageSamplers() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *
ritual_cute_shader_description_combined_image_samplers(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::InOutVariable>(
      self->combinedImageSamplers());
}

//  QList<QShaderDescription::InOutVariable>
//      QShaderDescription::separateImages() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *
ritual_cute_shader_description_separate_images(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::InOutVariable>(
      self->separateImages());
}

//  QList<QShaderDescription::InOutVariable>
//      QShaderDescription::separateSamplers() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *
ritual_cute_shader_description_separate_samplers(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::InOutVariable>(
      self->separateSamplers());
}

//  QList<QShaderDescription::InOutVariable>
//      QShaderDescription::storageImages() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::InOutVariable> *
ritual_cute_shader_description_storage_images(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::InOutVariable>(
      self->storageImages());
}

//  QList<QShaderDescription::BuiltinVariable>
//      QShaderDescription::inputBuiltinVariables() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BuiltinVariable> *
ritual_cute_shader_description_input_builtin_variables(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::BuiltinVariable>(
      self->inputBuiltinVariables());
}

//  QList<QShaderDescription::BuiltinVariable>
//      QShaderDescription::outputBuiltinVariables() const
extern "C" Q_DECL_EXPORT
QList<QShaderDescription::BuiltinVariable> *
ritual_cute_shader_description_output_builtin_variables(
    const QShaderDescription *self) {
  return new QList<QShaderDescription::BuiltinVariable>(
      self->outputBuiltinVariables());
}

//  std::array<uint, 3> QShaderDescription::computeShaderLocalSize() const
//  The three numbers are left in 'out', which Python made for them.
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_description_compute_shader_local_size(
    const QShaderDescription *self,
    unsigned int *out) {
  const std::array<uint, 3> size = self->computeShaderLocalSize();
  for (int i = 0; i < 3; ++i)
    out[i] = size[i];
}

//  uint QShaderDescription::tessellationOutputVertexCount() const
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_shader_description_tessellation_output_vertex_count(
    const QShaderDescription *self) {
  return self->tessellationOutputVertexCount();
}

//  QShaderDescription::TessellationMode
//      QShaderDescription::tessellationMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_description_tessellation_mode(
    const QShaderDescription *self) {
  return static_cast<int>(self->tessellationMode());
}

//  QShaderDescription::TessellationWindingOrder
//      QShaderDescription::tessellationWindingOrder() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_description_tessellation_winding_order(
    const QShaderDescription *self) {
  return static_cast<int>(self->tessellationWindingOrder());
}

//  QShaderDescription::TessellationPartitioning
//      QShaderDescription::tessellationPartitioning() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_description_tessellation_partitioning(
    const QShaderDescription *self) {
  return static_cast<int>(self->tessellationPartitioning());
}

//  bool operator==(const QShaderDescription &lhs, const QShaderDescription
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_description_equal(
    const QShaderDescription *lhs,
    const QShaderDescription *rhs) {
  return *lhs == *rhs;
}

//  the QMetaType of QShaderDescription,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderDescription() {
  return new QMetaType(QMetaType::fromType<QShaderDescription>());
}

