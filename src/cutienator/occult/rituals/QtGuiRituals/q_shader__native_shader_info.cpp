//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qshader.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qshader.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QShader::NativeShaderInfo::~NativeShaderInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QShader16NativeShaderInfoD1Ev(
    QShader::NativeShaderInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QShader::NativeShaderInfo::NativeShaderInfo()
extern "C" Q_DECL_EXPORT
QShader::NativeShaderInfo *ritual_ZN7QShader16NativeShaderInfoC1Ev() {
  return new QShader::NativeShaderInfo();
}

//  QShader::NativeShaderInfo::NativeShaderInfo(const
//      QShader::NativeShaderInfo &other)
extern "C" Q_DECL_EXPORT
QShader::NativeShaderInfo *ritual_ZN7QShader16NativeShaderInfoC1ERKS0_(
    const QShader::NativeShaderInfo *other) {
  return new QShader::NativeShaderInfo(*other);
}

//  reads the data member int QShader::NativeShaderInfo::flags
extern "C" Q_DECL_EXPORT
int ritual_get_7QShader16NativeShaderInfo5flags(
    QShader::NativeShaderInfo *self) {
  return self->flags;
}

//  writes the data member int QShader::NativeShaderInfo::flags
extern "C" Q_DECL_EXPORT
void ritual_set_7QShader16NativeShaderInfo5flags(
    QShader::NativeShaderInfo *self,
    int value) {
  self->flags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QShader::NativeShaderInfo, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShader_NativeShaderInfo() {
  return new QMetaType(QMetaType::fromType<QShader::NativeShaderInfo>());
}
