//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QShaderKey, which names one form of a shader among those a
//  QShader holds: the language, its version, and the variant. Qt
//  declares it in 'rhi/qshader.h' and gives and takes its objects in
//  'QShader::availableShaders', 'shader', 'setShader' and
//  'removeShader'. The last five are those of 'QList<QShaderKey>', the
//  list 'availableShaders' gives. The dev tooling writes no ritual file
//  for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshader.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetacontainer.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qdebug.h>

//  QShaderKey::QShaderKey()
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_cute_shader_key_new() {
  return new QShaderKey();
}

//  QShaderKey::QShaderKey(QShader::Source s, const QShaderVersion &sver,
//      QShader::Variant svar)
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_cute_shader_key_new_of(
    int s,
    const QShaderVersion *sver,
    int svar) {
  return new QShaderKey(
      static_cast<QShader::Source>(s), *sver,
      static_cast<QShader::Variant>(svar));
}

//  QShaderKey::QShaderKey(const QShaderKey &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_cute_shader_key_copy(const QShaderKey *other) {
  return new QShaderKey(*other);
}

//  QShaderKey::~QShaderKey(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_key_drop(QShaderKey *self) {
  delete self;
}

//  QShader::Source QShaderKey::source() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_key_source(const QShaderKey *self) {
  return static_cast<int>(self->source());
}

//  void QShaderKey::setSource(QShader::Source s)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_key_set_source(QShaderKey *self, int s) {
  self->setSource(static_cast<QShader::Source>(s));
}

//  QShaderVersion QShaderKey::sourceVersion() const
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_cute_shader_key_source_version(
    const QShaderKey *self) {
  return new QShaderVersion(self->sourceVersion());
}

//  void QShaderKey::setSourceVersion(const QShaderVersion &sver)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_key_set_source_version(
    QShaderKey *self,
    const QShaderVersion *sver) {
  self->setSourceVersion(*sver);
}

//  QShader::Variant QShaderKey::sourceVariant() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_key_source_variant(const QShaderKey *self) {
  return static_cast<int>(self->sourceVariant());
}

//  void QShaderKey::setSourceVariant(QShader::Variant svar)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_key_set_source_variant(QShaderKey *self, int svar) {
  self->setSourceVariant(static_cast<QShader::Variant>(svar));
}

//  bool operator==(const QShaderKey &lhs, const QShaderKey &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_key_equal(
    const QShaderKey *lhs,
    const QShaderKey *rhs) {
  return *lhs == *rhs;
}

//  bool operator<(const QShaderKey &lhs, const QShaderKey &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_key_less(
    const QShaderKey *lhs,
    const QShaderKey *rhs) {
  return *lhs < *rhs;
}

//  QList<QShaderKey>::QList()
extern "C" Q_DECL_EXPORT
QList<QShaderKey> *ritual_cute_shader_key_list_make() {
  return new QList<QShaderKey>();
}

//  the QMetaType of QList<QShaderKey>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_shader_key_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QShaderKey>>());
}

//  the QMetaSequence of QList<QShaderKey>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_shader_key_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QShaderKey>>());
}

//  void QList<QShaderKey>::append(const QShaderKey &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_key_list_add(
    QList<QShaderKey> *self,
    const QShaderKey *element) {
  self->append(*element);
}

//  qsizetype QList<QShaderKey>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_shader_key_list_size(const QList<QShaderKey> *self) {
  return self->size();
}

//  const QShaderKey &QList<QShaderKey>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QShaderKey *ritual_cute_shader_key_list_at(
    const QList<QShaderKey> *self,
    long long index) {
  return new QShaderKey(self->at(index));
}

//  QList<QShaderKey>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_key_list_drop(QList<QShaderKey> *self) {
  delete self;
}

//  the QMetaType of QShaderKey,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderKey() {
  return new QMetaType(QMetaType::fromType<QShaderKey>());
}

