//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercustommaterial_p
//  .h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercustommaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderCustomMaterial::TextureProperty::~TextureProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRenderCustomMaterial15TexturePropertyD1Ev(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qobjectdefs.h>

//  QSSGRenderCustomMaterial::TextureProperty::TextureProperty()
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial::TextureProperty *ritual_ZN24QSSGRenderCustomMaterial15TexturePropertyC1Ev() {
  return new QSSGRenderCustomMaterial::TextureProperty();
}

//  QSSGRenderCustomMaterial::TextureProperty::TextureProperty(const
//      QSSGRenderCustomMaterial::TextureProperty &other)
extern "C" Q_DECL_EXPORT
QSSGRenderCustomMaterial::TextureProperty *ritual_ZN24QSSGRenderCustomMaterial15TexturePropertyC1ERKS0_(
    const QSSGRenderCustomMaterial::TextureProperty *other) {
  return new QSSGRenderCustomMaterial::TextureProperty(*other);
}

//  reads the data member QQuick3DShaderUtilsTextureInput *
//      QSSGRenderCustomMaterial::TextureProperty::texInput
extern "C" Q_DECL_EXPORT
QQuick3DShaderUtilsTextureInput *ritual_get_24QSSGRenderCustomMaterial15TextureProperty8texInput(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->texInput;
}

//  writes the data member QQuick3DShaderUtilsTextureInput *
//      QSSGRenderCustomMaterial::TextureProperty::texInput
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty8texInput(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QQuick3DShaderUtilsTextureInput *value) {
  self->texInput = value;
}

//  reads the data member QSSGRenderImage *
//      QSSGRenderCustomMaterial::TextureProperty::texImage
extern "C" Q_DECL_EXPORT
QSSGRenderImage *ritual_get_24QSSGRenderCustomMaterial15TextureProperty8texImage(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->texImage;
}

//  writes the data member QSSGRenderImage *
//      QSSGRenderCustomMaterial::TextureProperty::texImage
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty8texImage(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderImage *value) {
  self->texImage = value;
}

//  reads the data member QByteArray
//      QSSGRenderCustomMaterial::TextureProperty::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QSSGRenderCustomMaterial15TextureProperty4name(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QSSGRenderCustomMaterial::TextureProperty::name
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty4name(
    QSSGRenderCustomMaterial::TextureProperty *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QSSGRenderShaderValue::Type
//      QSSGRenderCustomMaterial::TextureProperty::shaderDataType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderValue::Type ritual_get_24QSSGRenderCustomMaterial15TextureProperty14shaderDataType(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->shaderDataType;
}

//  writes the data member QSSGRenderShaderValue::Type
//      QSSGRenderCustomMaterial::TextureProperty::shaderDataType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty14shaderDataType(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderShaderValue::Type value) {
  self->shaderDataType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderCustomMaterial::TextureProperty::minFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_24QSSGRenderCustomMaterial15TextureProperty13minFilterType(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->minFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderCustomMaterial::TextureProperty::minFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty13minFilterType(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderTextureFilterOp value) {
  self->minFilterType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderCustomMaterial::TextureProperty::magFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_24QSSGRenderCustomMaterial15TextureProperty13magFilterType(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->magFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderCustomMaterial::TextureProperty::magFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty13magFilterType(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderTextureFilterOp value) {
  self->magFilterType = value;
}

//  reads the data member QSSGRenderTextureFilterOp
//      QSSGRenderCustomMaterial::TextureProperty::mipFilterType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFilterOp ritual_get_24QSSGRenderCustomMaterial15TextureProperty13mipFilterType(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->mipFilterType;
}

//  writes the data member QSSGRenderTextureFilterOp
//      QSSGRenderCustomMaterial::TextureProperty::mipFilterType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty13mipFilterType(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderTextureFilterOp value) {
  self->mipFilterType = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderCustomMaterial::TextureProperty::horizontalClampType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_24QSSGRenderCustomMaterial15TextureProperty19horizontalClampType(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->horizontalClampType;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderCustomMaterial::TextureProperty::horizontalClampType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty19horizontalClampType(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderTextureCoordOp value) {
  self->horizontalClampType = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderCustomMaterial::TextureProperty::verticalClampType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_24QSSGRenderCustomMaterial15TextureProperty17verticalClampType(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->verticalClampType;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderCustomMaterial::TextureProperty::verticalClampType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty17verticalClampType(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderTextureCoordOp value) {
  self->verticalClampType = value;
}

//  reads the data member QSSGRenderTextureCoordOp
//      QSSGRenderCustomMaterial::TextureProperty::zClampType
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCoordOp ritual_get_24QSSGRenderCustomMaterial15TextureProperty10zClampType(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->zClampType;
}

//  writes the data member QSSGRenderTextureCoordOp
//      QSSGRenderCustomMaterial::TextureProperty::zClampType
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty10zClampType(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QSSGRenderTextureCoordOp value) {
  self->zClampType = value;
}

//  reads the data member QQuick3DTexture *
//      QSSGRenderCustomMaterial::TextureProperty::lastConnectedTexture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_24QSSGRenderCustomMaterial15TextureProperty20lastConnectedTexture(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return self->lastConnectedTexture;
}

//  writes the data member QQuick3DTexture *
//      QSSGRenderCustomMaterial::TextureProperty::lastConnectedTexture
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty20lastConnectedTexture(
    QSSGRenderCustomMaterial::TextureProperty *self,
    QQuick3DTexture *value) {
  self->lastConnectedTexture = value;
}

//  reads the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::minFilterChangedConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_24QSSGRenderCustomMaterial15TextureProperty20minFilterChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return &self->minFilterChangedConn;
}

//  writes the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::minFilterChangedConn
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty20minFilterChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self,
    const QMetaObject::Connection *value) {
  self->minFilterChangedConn = *value;
}

//  reads the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::magFilterChangedConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_24QSSGRenderCustomMaterial15TextureProperty20magFilterChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return &self->magFilterChangedConn;
}

//  writes the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::magFilterChangedConn
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty20magFilterChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self,
    const QMetaObject::Connection *value) {
  self->magFilterChangedConn = *value;
}

//  reads the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::mipFilterChangedConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_24QSSGRenderCustomMaterial15TextureProperty20mipFilterChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return &self->mipFilterChangedConn;
}

//  writes the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::mipFilterChangedConn
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty20mipFilterChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self,
    const QMetaObject::Connection *value) {
  self->mipFilterChangedConn = *value;
}

//  reads the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::horizontalTilingChangedCon
//      n
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_24QSSGRenderCustomMaterial15TextureProperty27horizontalTilingChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return &self->horizontalTilingChangedConn;
}

//  writes the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::horizontalTilingChangedCon
//      n
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty27horizontalTilingChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self,
    const QMetaObject::Connection *value) {
  self->horizontalTilingChangedConn = *value;
}

//  reads the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::verticalTilingChangedConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_24QSSGRenderCustomMaterial15TextureProperty25verticalTilingChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return &self->verticalTilingChangedConn;
}

//  writes the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::verticalTilingChangedConn
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty25verticalTilingChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self,
    const QMetaObject::Connection *value) {
  self->verticalTilingChangedConn = *value;
}

//  reads the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::depthTilingChangedConn
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_24QSSGRenderCustomMaterial15TextureProperty22depthTilingChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self) {
  return &self->depthTilingChangedConn;
}

//  writes the data member QMetaObject::Connection
//      QSSGRenderCustomMaterial::TextureProperty::depthTilingChangedConn
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRenderCustomMaterial15TextureProperty22depthTilingChangedConn(
    QSSGRenderCustomMaterial::TextureProperty *self,
    const QMetaObject::Connection *value) {
  self->depthTilingChangedConn = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderCustomMaterial::TextureProperty, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderCustomMaterial_TextureProperty() {
  return new QMetaType(QMetaType::fromType<QSSGRenderCustomMaterial::TextureProperty>());
}
