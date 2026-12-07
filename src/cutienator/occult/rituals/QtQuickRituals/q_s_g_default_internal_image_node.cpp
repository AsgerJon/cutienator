//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgdefaultinternalimagenode_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgdefaultinternalimagenode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>

//  QSGDefaultInternalImageNode::QSGDefaultInternalImageNode(QSGDefaultRender
//      Context *rc)
extern "C" Q_DECL_EXPORT
QSGDefaultInternalImageNode *ritual_ZN27QSGDefaultInternalImageNodeC1EP23QSGDefaultRenderContext(
    QSGDefaultRenderContext *rc) {
  return new QSGDefaultInternalImageNode(rc);
}

//  void
//      QSGDefaultInternalImageNode::setMipmapFiltering(QSGTexture::Filtering
//      filtering)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSGDefaultInternalImageNode18setMipmapFilteringEN10QSGTexture9FilteringE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::Filtering filtering) {
  self->setMipmapFiltering(filtering);
}

//  void QSGDefaultInternalImageNode::setFiltering(QSGTexture::Filtering
//      filtering)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSGDefaultInternalImageNode12setFilteringEN10QSGTexture9FilteringE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::Filtering filtering) {
  self->setFiltering(filtering);
}

//  void
//      QSGDefaultInternalImageNode::setHorizontalWrapMode(QSGTexture::WrapMo
//      de wrapMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSGDefaultInternalImageNode21setHorizontalWrapModeEN10QSGTexture8WrapModeE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::WrapMode wrapMode) {
  self->setHorizontalWrapMode(wrapMode);
}

//  void
//      QSGDefaultInternalImageNode::setVerticalWrapMode(QSGTexture::WrapMode
//      wrapMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSGDefaultInternalImageNode19setVerticalWrapModeEN10QSGTexture8WrapModeE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::WrapMode wrapMode) {
  self->setVerticalWrapMode(wrapMode);
}

//  void QSGDefaultInternalImageNode::updateMaterialAntialiasing()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSGDefaultInternalImageNode26updateMaterialAntialiasingEv(
    QSGDefaultInternalImageNode *self) {
  self->updateMaterialAntialiasing();
}

//  void QSGDefaultInternalImageNode::setMaterialTexture(QSGTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QSGDefaultInternalImageNode18setMaterialTextureEP10QSGTexture(
    QSGDefaultInternalImageNode *self,
    QSGTexture *texture) {
  self->setMaterialTexture(texture);
}

//  QSGTexture *QSGDefaultInternalImageNode::materialTexture() const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK27QSGDefaultInternalImageNode15materialTextureEv(
    const QSGDefaultInternalImageNode *self) {
  return self->materialTexture();
}

//  bool QSGDefaultInternalImageNode::updateMaterialBlending()
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QSGDefaultInternalImageNode22updateMaterialBlendingEv(
    QSGDefaultInternalImageNode *self) {
  return self->updateMaterialBlending();
}

//  bool QSGDefaultInternalImageNode::supportsWrap(const QSize &size) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QSGDefaultInternalImageNode12supportsWrapERK5QSize(
    const QSGDefaultInternalImageNode *self,
    const QSize *size) {
  return self->supportsWrap(*size);
}

//  void
//      QSGDefaultInternalImageNode::setMipmapFiltering(QSGTexture::Filtering
//      filtering)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QSGDefaultInternalImageNode18setMipmapFilteringEN10QSGTexture9FilteringE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::Filtering filtering) {
  self->QSGDefaultInternalImageNode::setMipmapFiltering(filtering);
}

//  void QSGDefaultInternalImageNode::setFiltering(QSGTexture::Filtering
//      filtering)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QSGDefaultInternalImageNode12setFilteringEN10QSGTexture9FilteringE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::Filtering filtering) {
  self->QSGDefaultInternalImageNode::setFiltering(filtering);
}

//  void
//      QSGDefaultInternalImageNode::setHorizontalWrapMode(QSGTexture::WrapMo
//      de wrapMode)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QSGDefaultInternalImageNode21setHorizontalWrapModeEN10QSGTexture8WrapModeE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::WrapMode wrapMode) {
  self->QSGDefaultInternalImageNode::setHorizontalWrapMode(wrapMode);
}

//  void
//      QSGDefaultInternalImageNode::setVerticalWrapMode(QSGTexture::WrapMode
//      wrapMode)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QSGDefaultInternalImageNode19setVerticalWrapModeEN10QSGTexture8WrapModeE(
    QSGDefaultInternalImageNode *self,
    QSGTexture::WrapMode wrapMode) {
  self->QSGDefaultInternalImageNode::setVerticalWrapMode(wrapMode);
}

//  void QSGDefaultInternalImageNode::updateMaterialAntialiasing()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QSGDefaultInternalImageNode26updateMaterialAntialiasingEv(
    QSGDefaultInternalImageNode *self) {
  self->QSGDefaultInternalImageNode::updateMaterialAntialiasing();
}

//  void QSGDefaultInternalImageNode::setMaterialTexture(QSGTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QSGDefaultInternalImageNode18setMaterialTextureEP10QSGTexture(
    QSGDefaultInternalImageNode *self,
    QSGTexture *texture) {
  self->QSGDefaultInternalImageNode::setMaterialTexture(texture);
}

//  QSGTexture *QSGDefaultInternalImageNode::materialTexture() const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_own_ZNK27QSGDefaultInternalImageNode15materialTextureEv(
    const QSGDefaultInternalImageNode *self) {
  return self->QSGDefaultInternalImageNode::materialTexture();
}

//  bool QSGDefaultInternalImageNode::updateMaterialBlending()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN27QSGDefaultInternalImageNode22updateMaterialBlendingEv(
    QSGDefaultInternalImageNode *self) {
  return self->QSGDefaultInternalImageNode::updateMaterialBlending();
}

//  bool QSGDefaultInternalImageNode::supportsWrap(const QSize &size) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK27QSGDefaultInternalImageNode12supportsWrapERK5QSize(
    const QSGDefaultInternalImageNode *self,
    const QSize *size) {
  return self->QSGDefaultInternalImageNode::supportsWrap(*size);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSGDefaultRenderContext *
//      QSGDefaultInternalImageNode::m_rc
extern "C" Q_DECL_EXPORT
QSGDefaultRenderContext *ritual_get_27QSGDefaultInternalImageNode4m_rc(
    QSGDefaultInternalImageNode *self) {
  return self->m_rc;
}

//  writes the data member QSGDefaultRenderContext *
//      QSGDefaultInternalImageNode::m_rc
extern "C" Q_DECL_EXPORT
void ritual_set_27QSGDefaultInternalImageNode4m_rc(
    QSGDefaultInternalImageNode *self,
    QSGDefaultRenderContext *value) {
  self->m_rc = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDefaultInternalImageNode, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDefaultInternalImageNode() {
  return new QMetaType(QMetaType::fromType<QSGDefaultInternalImageNode>());
}
