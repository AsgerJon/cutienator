//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QShader, a shader as Qt's tool 'qsb' bakes it, in the forms the
//  backends of Qt's rendering layer take. Qt declares it in
//  'rhi/qshader.h' and takes its objects in 'QRhiShaderStage'. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshader.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QShader::QShader()
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_shader_new() {
  return new QShader();
}

//  QShader::QShader(const QShader &other)
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_shader_copy(const QShader *other) {
  return new QShader(*other);
}

//  QShader::~QShader()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_drop(QShader *self) {
  delete self;
}

//  void QShader::detach()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_detach(QShader *self) {
  self->detach();
}

//  bool QShader::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_is_valid(const QShader *self) {
  return self->isValid();
}

//  Stage QShader::stage() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_stage(const QShader *self) {
  return static_cast<int>(self->stage());
}

//  void QShader::setStage(Stage stage)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_set_stage(QShader *self, int stage) {
  self->setStage(static_cast<QShader::Stage>(stage));
}

//  QByteArray QShader::serialized(SerializedFormatVersion version) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_serialized(const QShader *self, int version) {
  return new QByteArray(self->serialized(
      static_cast<QShader::SerializedFormatVersion>(version)));
}

//  static QShader QShader::fromSerialized(const QByteArray &data)
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_shader_from_serialized(const QByteArray *data) {
  return new QShader(QShader::fromSerialized(*data));
}

//  bool operator==(const QShader &a, const QShader &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_equal(const QShader *a, const QShader *b) {
  return *a == *b;
}

//  QList<QShaderKey> QShader::availableShaders() const
extern "C" Q_DECL_EXPORT
QList<QShaderKey> *ritual_cute_shader_available_shaders(
    const QShader *self) {
  return new QList<QShaderKey>(self->availableShaders());
}

//  QShaderCode QShader::shader(const QShaderKey &key) const
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_cute_shader_shader(
    const QShader *self,
    const QShaderKey *key) {
  return new QShaderCode(self->shader(*key));
}

//  void QShader::setShader(const QShaderKey &key, const QShaderCode
//      &shader)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_set_shader(
    QShader *self,
    const QShaderKey *key,
    const QShaderCode *shader) {
  self->setShader(*key, *shader);
}

//  void QShader::removeShader(const QShaderKey &key)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_remove_shader(
    QShader *self,
    const QShaderKey *key) {
  self->removeShader(*key);
}

//  QShaderDescription QShader::description() const
extern "C" Q_DECL_EXPORT
QShaderDescription *ritual_cute_shader_description(const QShader *self) {
  return new QShaderDescription(self->description());
}

//  void QShader::setDescription(const QShaderDescription &desc)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_set_description(
    QShader *self,
    const QShaderDescription *desc) {
  self->setDescription(*desc);
}

//  QShader::NativeResourceBindingMap QShader::nativeResourceBindingMap(
//      const QShaderKey &key) const
//  Qt's map is a 'QMap<int, std::pair<int, int>>', and a std::pair has no
//  cute class: the map goes back as one list of numbers, three for each
//  entry (the binding, then the two numbers of its pair), in the order of
//  the bindings, of which Python makes a dict.
extern "C" Q_DECL_EXPORT
QList<int> *ritual_cute_shader_native_resource_binding_map(
    const QShader *self,
    const QShaderKey *key) {
  const QShader::NativeResourceBindingMap map =
      self->nativeResourceBindingMap(*key);
  QList<int> *flat = new QList<int>();
  flat->reserve(3 * map.size());
  for (auto it = map.cbegin(); it != map.cend(); ++it) {
    flat->append(it.key());
    flat->append(it.value().first);
    flat->append(it.value().second);
  }
  return flat;
}

//  void QShader::setResourceBindingMap(const QShaderKey &key, const
//      NativeResourceBindingMap &map)
//  Takes the map as one list of numbers, three for each entry, as
//  'ritual_cute_shader_native_resource_binding_map' gives it. Python
//  hands over whole entries alone.
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_set_resource_binding_map(
    QShader *self,
    const QShaderKey *key,
    const QList<int> *flat) {
  QShader::NativeResourceBindingMap map;
  for (qsizetype i = 0; i + 2 < flat->size(); i += 3) {
    map.insert(flat->at(i), {flat->at(i + 1), flat->at(i + 2)});
  }
  self->setResourceBindingMap(*key, map);
}

//  void QShader::removeResourceBindingMap(const QShaderKey &key)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_remove_resource_binding_map(
    QShader *self,
    const QShaderKey *key) {
  self->removeResourceBindingMap(*key);
}

//  QShader::SeparateToCombinedImageSamplerMappingList
//      QShader::separateToCombinedImageSamplerMappingList(const QShaderKey
//      &key) const
extern "C" Q_DECL_EXPORT
QShader::SeparateToCombinedImageSamplerMappingList *
ritual_cute_shader_separate_to_combined_list(
    const QShader *self,
    const QShaderKey *key) {
  return new QShader::SeparateToCombinedImageSamplerMappingList(
      self->separateToCombinedImageSamplerMappingList(*key));
}

//  void QShader::setSeparateToCombinedImageSamplerMappingList(const
//      QShaderKey &key, const SeparateToCombinedImageSamplerMappingList
//      &list)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_set_separate_to_combined_list(
    QShader *self,
    const QShaderKey *key,
    const QShader::SeparateToCombinedImageSamplerMappingList *list) {
  self->setSeparateToCombinedImageSamplerMappingList(*key, *list);
}

//  void QShader::removeSeparateToCombinedImageSamplerMappingList(const
//      QShaderKey &key)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_remove_separate_to_combined_list(
    QShader *self,
    const QShaderKey *key) {
  self->removeSeparateToCombinedImageSamplerMappingList(*key);
}

//  QShader::NativeShaderInfo QShader::nativeShaderInfo(const QShaderKey
//      &key) const
extern "C" Q_DECL_EXPORT
QShader::NativeShaderInfo *ritual_cute_shader_native_shader_info(
    const QShader *self,
    const QShaderKey *key) {
  return new QShader::NativeShaderInfo(self->nativeShaderInfo(*key));
}

//  void QShader::setNativeShaderInfo(const QShaderKey &key, const
//      NativeShaderInfo &info)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_set_native_shader_info(
    QShader *self,
    const QShaderKey *key,
    const QShader::NativeShaderInfo *info) {
  self->setNativeShaderInfo(*key, *info);
}

//  void QShader::removeNativeShaderInfo(const QShaderKey &key)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_remove_native_shader_info(
    QShader *self,
    const QShaderKey *key) {
  self->removeNativeShaderInfo(*key);
}

//  void QShader::swap(QShader &other)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_swap(QShader *self, QShader *other) {
  self->swap(*other);
}

//  the QMetaType of QShader,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShader() {
  return new QMetaType(QMetaType::fromType<QShader>());
}

