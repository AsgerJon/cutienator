//  Written by hand on 2026-12-14, on his order of that day: the rituals of
//  QShader::NativeShaderInfo, a struct Qt writes inside QShader: what the
//  translation of one form of a shader added to it that its source does
//  not have, as the buffers a tessellation shader of Metal needs: a
//  number of flags and a map from a number to the binding of a buffer.
//  Qt declares it in 'rhi/qshader.h' and gives its objects in
//  'QShader::nativeShaderInfo'. It has data members alone, each read and
//  written by rituals of its own; the member that is a class of Qt is
//  read in place. The dev tooling writes no ritual file for a class of
//  that folder.
#include <QtGui/rhi/qshader.h>
#include <QtCore/qmap.h>

//  QShader::NativeShaderInfo::NativeShaderInfo(), which the compiler
//      writes: every data member as Qt's declaration sets it
extern "C" Q_DECL_EXPORT
QShader::NativeShaderInfo *ritual_cute_shader_native_info_new() {
  return new QShader::NativeShaderInfo();
}

//  QShader::NativeShaderInfo::NativeShaderInfo(const
//      QShader::NativeShaderInfo &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QShader::NativeShaderInfo *ritual_cute_shader_native_info_copy(
    const QShader::NativeShaderInfo *other) {
  return new QShader::NativeShaderInfo(*other);
}

//  QShader::NativeShaderInfo::~NativeShaderInfo(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_native_info_drop(QShader::NativeShaderInfo *self) {
  delete self;
}

//  reads the data member int QShader::NativeShaderInfo::flags
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_native_info_flags(
    const QShader::NativeShaderInfo *self) {
  return self->flags;
}

//  writes the data member int QShader::NativeShaderInfo::flags
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_native_info_set_flags(
    QShader::NativeShaderInfo *self,
    int value) {
  self->flags = value;
}

//  reads the data member QMap<int, int>
//      QShader::NativeShaderInfo::extraBufferBindings
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QMap<int, int> *ritual_cute_shader_native_info_extra_buffer_bindings(
    QShader::NativeShaderInfo *self) {
  return &self->extraBufferBindings;
}

//  writes the data member QMap<int, int>
//      QShader::NativeShaderInfo::extraBufferBindings
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_native_info_set_extra_buffer_bindings(
    QShader::NativeShaderInfo *self,
    const QMap<int, int> *value) {
  self->extraBufferBindings = *value;
}
