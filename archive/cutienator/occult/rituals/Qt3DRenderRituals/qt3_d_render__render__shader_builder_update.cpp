//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/shaderbuilder_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/shaderbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::ShaderBuilderUpdate::~ShaderBuilderUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render19ShaderBuilderUpdateD1Ev(
    Qt3DRender::Render::ShaderBuilderUpdate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qbytearray.h>

//  Qt3DRender::Render::ShaderBuilderUpdate::ShaderBuilderUpdate()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderBuilderUpdate *ritual_ZN10Qt3DRender6Render19ShaderBuilderUpdateC1Ev() {
  return new Qt3DRender::Render::ShaderBuilderUpdate();
}

//  Qt3DRender::Render::ShaderBuilderUpdate::ShaderBuilderUpdate(const
//      Qt3DRender::Render::ShaderBuilderUpdate &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderBuilderUpdate *ritual_ZN10Qt3DRender6Render19ShaderBuilderUpdateC1ERKS1_(
    const Qt3DRender::Render::ShaderBuilderUpdate *other) {
  return new Qt3DRender::Render::ShaderBuilderUpdate(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::ShaderBuilderUpdate::builderId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render19ShaderBuilderUpdate9builderId(
    Qt3DRender::Render::ShaderBuilderUpdate *self) {
  return &self->builderId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::ShaderBuilderUpdate::builderId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render19ShaderBuilderUpdate9builderId(
    Qt3DRender::Render::ShaderBuilderUpdate *self,
    const Qt3DCore::QNodeId *value) {
  self->builderId = *value;
}

//  reads the data member Qt3DRender::QShaderProgram::ShaderType
//      Qt3DRender::Render::ShaderBuilderUpdate::shaderType
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram::ShaderType ritual_get_10Qt3DRender6Render19ShaderBuilderUpdate10shaderType(
    Qt3DRender::Render::ShaderBuilderUpdate *self) {
  return self->shaderType;
}

//  writes the data member Qt3DRender::QShaderProgram::ShaderType
//      Qt3DRender::Render::ShaderBuilderUpdate::shaderType
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render19ShaderBuilderUpdate10shaderType(
    Qt3DRender::Render::ShaderBuilderUpdate *self,
    Qt3DRender::QShaderProgram::ShaderType value) {
  self->shaderType = value;
}

//  reads the data member QByteArray
//      Qt3DRender::Render::ShaderBuilderUpdate::shaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender6Render19ShaderBuilderUpdate10shaderCode(
    Qt3DRender::Render::ShaderBuilderUpdate *self) {
  return &self->shaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::Render::ShaderBuilderUpdate::shaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render19ShaderBuilderUpdate10shaderCode(
    Qt3DRender::Render::ShaderBuilderUpdate *self,
    const QByteArray *value) {
  self->shaderCode = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::ShaderBuilderUpdate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_ShaderBuilderUpdate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::ShaderBuilderUpdate>());
}
