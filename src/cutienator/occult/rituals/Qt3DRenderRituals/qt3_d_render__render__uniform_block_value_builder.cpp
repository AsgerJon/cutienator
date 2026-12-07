//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/uniformblockbuilder_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/uniformblockbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::UniformBlockValueBuilder::~UniformBlockValueBuilder()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilderD1Ev(
    Qt3DRender::Render::UniformBlockValueBuilder *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  Qt3DRender::Render::UniformBlockValueBuilder::UniformBlockValueBuilder(co
//      nst Qt3DRender::Render::UniformBlockValueBuilder &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::UniformBlockValueBuilder *ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilderC1ERKS1_(
    const Qt3DRender::Render::UniformBlockValueBuilder *other) {
  return new Qt3DRender::Render::UniformBlockValueBuilder(*other);
}

//  reads the data member UniformBlockValueBuilderHash
//      Qt3DRender::Render::UniformBlockValueBuilder::activeUniformNamesToVal
//      ue
extern "C" Q_DECL_EXPORT
QHash<int, QVariant> *ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder25activeUniformNamesToValue(
    Qt3DRender::Render::UniformBlockValueBuilder *self) {
  return &self->activeUniformNamesToValue;
}

//  writes the data member UniformBlockValueBuilderHash
//      Qt3DRender::Render::UniformBlockValueBuilder::activeUniformNamesToVal
//      ue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render24UniformBlockValueBuilder25activeUniformNamesToValue(
    Qt3DRender::Render::UniformBlockValueBuilder *self,
    const QHash<int, QVariant> *value) {
  self->activeUniformNamesToValue = *value;
}

//  reads the data member const std::vector<int> &
//      Qt3DRender::Render::UniformBlockValueBuilder::m_uniformNamesIds
extern "C" Q_DECL_EXPORT
const std::vector<int> *ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder17m_uniformNamesIds(
    Qt3DRender::Render::UniformBlockValueBuilder *self) {
  return &(self->m_uniformNamesIds);
}

//  reads the data member ShaderDataManager *
//      Qt3DRender::Render::UniformBlockValueBuilder::m_shaderDataManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::ShaderDataManager *ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder19m_shaderDataManager(
    Qt3DRender::Render::UniformBlockValueBuilder *self) {
  return self->m_shaderDataManager;
}

//  writes the data member ShaderDataManager *
//      Qt3DRender::Render::UniformBlockValueBuilder::m_shaderDataManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render24UniformBlockValueBuilder19m_shaderDataManager(
    Qt3DRender::Render::UniformBlockValueBuilder *self,
    Qt3DRender::Render::ShaderDataManager *value) {
  self->m_shaderDataManager = value;
}

//  reads the data member TextureManager *
//      Qt3DRender::Render::UniformBlockValueBuilder::m_textureManager
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureManager *ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder16m_textureManager(
    Qt3DRender::Render::UniformBlockValueBuilder *self) {
  return self->m_textureManager;
}

//  writes the data member TextureManager *
//      Qt3DRender::Render::UniformBlockValueBuilder::m_textureManager
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render24UniformBlockValueBuilder16m_textureManager(
    Qt3DRender::Render::UniformBlockValueBuilder *self,
    Qt3DRender::Render::TextureManager *value) {
  self->m_textureManager = value;
}

//  reads the data member const Matrix4x4 &
//      Qt3DRender::Render::UniformBlockValueBuilder::m_viewMatrix
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_10Qt3DRender6Render24UniformBlockValueBuilder12m_viewMatrix(
    Qt3DRender::Render::UniformBlockValueBuilder *self) {
  return new QMatrix4x4([](const auto &member) -> QMatrix4x4 {
    if constexpr (std::is_same_v<
        std::decay_t<decltype(member)>, QMatrix4x4>) {
      return member;
    } else {
      return member.toQMatrix4x4();
    }
  }(self->m_viewMatrix));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qstring.h>

//  void Qt3DRender::Render::UniformBlockValueBuilder::buildActiveUniformName
//      ValueMapHelper(const ShaderData *currentShaderData, const QString
//      &blockName, const int propertyInBlockNameId, const int
//      propertyNameId, const ShaderData::PropertyValue *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilder36buildActiveUniformNameValueMapHelperEPKNS0_10ShaderDataERK7QStringiiPKNS2_13PropertyValueE(
    Qt3DRender::Render::UniformBlockValueBuilder *self,
    const Qt3DRender::Render::ShaderData *currentShaderData,
    const QString *blockName,
    int propertyInBlockNameId,
    int propertyNameId,
    const Qt3DRender::Render::ShaderData::PropertyValue *value) {
  self->buildActiveUniformNameValueMapHelper(
      currentShaderData,
      *blockName,
      propertyInBlockNameId,
      propertyNameId,
      value);
}

//  void Qt3DRender::Render::UniformBlockValueBuilder::buildActiveUniformName
//      ValueMapStructHelper(ShaderData *rShaderData, const QString
//      &blockName, const QString &qmlPropertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render24UniformBlockValueBuilder42buildActiveUniformNameValueMapStructHelperEPNS0_10ShaderDataERK7QStringS6_(
    Qt3DRender::Render::UniformBlockValueBuilder *self,
    Qt3DRender::Render::ShaderData *rShaderData,
    const QString *blockName,
    const QString *qmlPropertyName) {
  self->buildActiveUniformNameValueMapStructHelper(
      rShaderData,
      *blockName,
      *qmlPropertyName);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::UniformBlockValueBuilder, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_UniformBlockValueBuilder() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::UniformBlockValueBuilder>());
}
