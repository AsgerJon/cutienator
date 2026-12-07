//  Written by dev_tooling.RitualGenerator from the records of
//  QtShaderTools/6.12.0/QtShaderTools/private/qspirvshader_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtShaderTools/QtShaderTools>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtShaderTools/private/qspirvshader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpirvShader::MultiViewInfo::~MultiViewInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSpirvShader13MultiViewInfoD1Ev(
    QSpirvShader::MultiViewInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSpirvShader::MultiViewInfo::MultiViewInfo()
extern "C" Q_DECL_EXPORT
QSpirvShader::MultiViewInfo *ritual_ZN12QSpirvShader13MultiViewInfoC1Ev() {
  return new QSpirvShader::MultiViewInfo();
}

//  QSpirvShader::MultiViewInfo::MultiViewInfo(const
//      QSpirvShader::MultiViewInfo &other)
extern "C" Q_DECL_EXPORT
QSpirvShader::MultiViewInfo *ritual_ZN12QSpirvShader13MultiViewInfoC1ERKS0_(
    const QSpirvShader::MultiViewInfo *other) {
  return new QSpirvShader::MultiViewInfo(*other);
}

//  reads the data member int QSpirvShader::MultiViewInfo::viewCount
extern "C" Q_DECL_EXPORT
int ritual_get_12QSpirvShader13MultiViewInfo9viewCount(
    QSpirvShader::MultiViewInfo *self) {
  return self->viewCount;
}

//  writes the data member int QSpirvShader::MultiViewInfo::viewCount
extern "C" Q_DECL_EXPORT
void ritual_set_12QSpirvShader13MultiViewInfo9viewCount(
    QSpirvShader::MultiViewInfo *self,
    int value) {
  self->viewCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSpirvShader::MultiViewInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSpirvShader_MultiViewInfo() {
  return new QMetaType(QMetaType::fromType<QSpirvShader::MultiViewInfo>());
}
