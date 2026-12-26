//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QShaderVersion, the version of the language a form of a shader is
//  written in, as 440 of GLSL or 300 of the GLSL of OpenGL ES. Qt
//  declares it in 'rhi/qshader.h' and gives and takes its objects in
//  QShaderKey. The dev tooling writes no ritual file for a class of
//  that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qshader.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QShaderVersion::QShaderVersion()
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_cute_shader_version_new() {
  return new QShaderVersion();
}

//  QShaderVersion::QShaderVersion(int v, Flags f)
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_cute_shader_version_new_of(int v, int f) {
  return new QShaderVersion(v, QShaderVersion::Flags::fromInt(f));
}

//  QShaderVersion::QShaderVersion(const QShaderVersion &other), which
//      the compiler writes
extern "C" Q_DECL_EXPORT
QShaderVersion *ritual_cute_shader_version_copy(
    const QShaderVersion *other) {
  return new QShaderVersion(*other);
}

//  QShaderVersion::~QShaderVersion(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_version_drop(QShaderVersion *self) {
  delete self;
}

//  int QShaderVersion::version() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_version_version(const QShaderVersion *self) {
  return self->version();
}

//  void QShaderVersion::setVersion(int v)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_version_set_version(QShaderVersion *self, int v) {
  self->setVersion(v);
}

//  Flags QShaderVersion::flags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_version_flags(const QShaderVersion *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QShaderVersion::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_version_set_flags(QShaderVersion *self, int f) {
  self->setFlags(QShaderVersion::Flags::fromInt(f));
}

//  bool operator==(const QShaderVersion &lhs, const QShaderVersion &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_version_equal(
    const QShaderVersion *lhs,
    const QShaderVersion *rhs) {
  return *lhs == *rhs;
}

//  bool operator<(const QShaderVersion &lhs, const QShaderVersion &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_version_less(
    const QShaderVersion *lhs,
    const QShaderVersion *rhs) {
  return *lhs < *rhs;
}

//  the QMetaType of QShaderVersion,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShaderVersion() {
  return new QMetaType(QMetaType::fromType<QShaderVersion>());
}

