//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QShaderCode, one form of a shader: its text or its bytes, and the
//  name of the function it begins at. Qt declares it in 'rhi/qshader.h'
//  and gives and takes its objects in 'QShader::shader' and
//  'QShader::setShader'. The dev tooling writes no ritual file for a
//  class of that folder.
#include <QtGui/rhi/qshader.h>

//  QShaderCode::QShaderCode()
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_cute_shader_code_new() {
  return new QShaderCode();
}

//  QShaderCode::QShaderCode(const QByteArray &code, const QByteArray
//      &entry)
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_cute_shader_code_new_of(
    const QByteArray *code,
    const QByteArray *entry) {
  return new QShaderCode(*code, *entry);
}

//  QShaderCode::QShaderCode(const QShaderCode &other), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
QShaderCode *ritual_cute_shader_code_copy(const QShaderCode *other) {
  return new QShaderCode(*other);
}

//  QShaderCode::~QShaderCode(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_code_drop(QShaderCode *self) {
  delete self;
}

//  QByteArray QShaderCode::shader() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_code_shader(const QShaderCode *self) {
  return new QByteArray(self->shader());
}

//  void QShaderCode::setShader(const QByteArray &code)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_code_set_shader(
    QShaderCode *self,
    const QByteArray *code) {
  self->setShader(*code);
}

//  QByteArray QShaderCode::entryPoint() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_code_entry_point(const QShaderCode *self) {
  return new QByteArray(self->entryPoint());
}

//  void QShaderCode::setEntryPoint(const QByteArray &entry)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_code_set_entry_point(
    QShaderCode *self,
    const QByteArray *entry) {
  self->setEntryPoint(*entry);
}

//  bool operator==(const QShaderCode &lhs, const QShaderCode &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_code_equal(
    const QShaderCode *lhs,
    const QShaderCode *rhs) {
  return *lhs == *rhs;
}
