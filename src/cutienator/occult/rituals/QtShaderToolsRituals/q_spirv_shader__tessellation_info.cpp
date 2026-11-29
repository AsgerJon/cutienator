//  Written by dev_tooling.RitualGenerator from the records of
//  QtShaderTools/6.12.0/QtShaderTools/private/qspirvshader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtShaderTools/QtShaderTools>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtShaderTools/6.12.0/QtShaderTools/private/qspirvshader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpirvShader::TessellationInfo::~TessellationInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSpirvShader16TessellationInfoD1Ev(
    QSpirvShader::TessellationInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSpirvShader::TessellationInfo::TessellationInfo()
extern "C" Q_DECL_EXPORT
QSpirvShader::TessellationInfo *ritual_ZN12QSpirvShader16TessellationInfoC1Ev() {
  return new QSpirvShader::TessellationInfo();
}

//  QSpirvShader::TessellationInfo::TessellationInfo(const
//      QSpirvShader::TessellationInfo &other)
extern "C" Q_DECL_EXPORT
QSpirvShader::TessellationInfo *ritual_ZN12QSpirvShader16TessellationInfoC1ERKS0_(
    const QSpirvShader::TessellationInfo *other) {
  return new QSpirvShader::TessellationInfo(*other);
}
