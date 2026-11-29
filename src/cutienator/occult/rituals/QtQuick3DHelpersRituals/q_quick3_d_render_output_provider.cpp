//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DHelpe
//  rs/6.12.0/QtQuick3DHelpers/private/qquick3drenderoutputprovider_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/qquick3drenderoutputprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  Only a class built on QQuick3DRenderOutputProvider may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DRenderOutputProvider : QQuick3DRenderOutputProvider {
  using QQuick3DRenderOutputProvider::updateSpatialNode;
  using QQuick3DRenderOutputProvider::markAllDirty;
};

//  const QMetaObject *QQuick3DRenderOutputProvider::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QQuick3DRenderOutputProvider10metaObjectEv(
    const QQuick3DRenderOutputProvider *self) {
  return self->metaObject();
}

//  void *QQuick3DRenderOutputProvider::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QQuick3DRenderOutputProvider11qt_metacastEPKc(
    QQuick3DRenderOutputProvider *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DRenderOutputProvider::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QQuick3DRenderOutputProvider11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DRenderOutputProvider *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DRenderOutputProvider::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QQuick3DRenderOutputProvider2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DRenderOutputProvider::tr(s, c, n));
}

//  QQuick3DRenderOutputProvider::QQuick3DRenderOutputProvider(QQuick3DObject
//      *parent)
extern "C" Q_DECL_EXPORT
QQuick3DRenderOutputProvider *ritual_ZN28QQuick3DRenderOutputProviderC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new QQuick3DRenderOutputProvider(parent);
}

//  TextureSource QQuick3DRenderOutputProvider::textureSource() const
extern "C" Q_DECL_EXPORT
QQuick3DRenderOutputProvider::TextureSource ritual_ZNK28QQuick3DRenderOutputProvider13textureSourceEv(
    const QQuick3DRenderOutputProvider *self) {
  return self->textureSource();
}

//  void QQuick3DRenderOutputProvider::setTextureSource(TextureSource
//      newTextureSource)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider16setTextureSourceENS_13TextureSourceE(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderOutputProvider::TextureSource newTextureSource) {
  self->setTextureSource(newTextureSource);
}

//  QQuick3DRenderPass *QQuick3DRenderOutputProvider::renderPass() const
extern "C" Q_DECL_EXPORT
QQuick3DRenderPass *ritual_ZNK28QQuick3DRenderOutputProvider10renderPassEv(
    const QQuick3DRenderOutputProvider *self) {
  return self->renderPass();
}

//  void QQuick3DRenderOutputProvider::setRenderPass(QQuick3DRenderPass
//      *newRenderPass)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider13setRenderPassEP18QQuick3DRenderPass(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderPass *newRenderPass) {
  self->setRenderPass(newRenderPass);
}

//  AttachmentSelector QQuick3DRenderOutputProvider::attachmentSelector()
//      const
extern "C" Q_DECL_EXPORT
QQuick3DRenderOutputProvider::AttachmentSelector ritual_ZNK28QQuick3DRenderOutputProvider18attachmentSelectorEv(
    const QQuick3DRenderOutputProvider *self) {
  return self->attachmentSelector();
}

//  void
//      QQuick3DRenderOutputProvider::setAttachmentSelector(AttachmentSelecto
//      r newAttachmentSelector)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider21setAttachmentSelectorENS_18AttachmentSelectorE(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderOutputProvider::AttachmentSelector newAttachmentSelector) {
  self->setAttachmentSelector(newAttachmentSelector);
}

//  void QQuick3DRenderOutputProvider::textureSourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider20textureSourceChangedEv(
    QQuick3DRenderOutputProvider *self) {
  self->textureSourceChanged();
}

//  void QQuick3DRenderOutputProvider::renderPassChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider17renderPassChangedEv(
    QQuick3DRenderOutputProvider *self) {
  self->renderPassChanged();
}

//  void QQuick3DRenderOutputProvider::attachmentSelectorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider25attachmentSelectorChangedEv(
    QQuick3DRenderOutputProvider *self) {
  self->attachmentSelectorChanged();
}

//  QSSGRenderGraphObject
//      *QQuick3DRenderOutputProvider::updateSpatialNode(QSSGRenderGraphObjec
//      t *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN28QQuick3DRenderOutputProvider17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DRenderOutputProvider *self,
    QSSGRenderGraphObject *node) {
  return self->updateSpatialNode(node);
}

//  void QQuick3DRenderOutputProvider::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider12markAllDirtyEv(
    QQuick3DRenderOutputProvider *self) {
  self->markAllDirty();
}

//  void QQuick3DRenderOutputProvider::markDirty(DirtyType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuick3DRenderOutputProvider9markDirtyENS_9DirtyTypeE(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderOutputProvider::DirtyType type) {
  self->markDirty(type);
}

//  QSSGRenderGraphObject
//      *QQuick3DRenderOutputProvider::updateSpatialNode(QSSGRenderGraphObjec
//      t *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN28QQuick3DRenderOutputProvider17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DRenderOutputProvider *self,
    QSSGRenderGraphObject *node) {
  return static_cast<OwnQQuick3DRenderOutputProvider *>(self)->OwnQQuick3DRenderOutputProvider::updateSpatialNode(
      node);
}

//  void QQuick3DRenderOutputProvider::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28QQuick3DRenderOutputProvider12markAllDirtyEv(
    QQuick3DRenderOutputProvider *self) {
  static_cast<OwnQQuick3DRenderOutputProvider *>(self)->OwnQQuick3DRenderOutputProvider::markAllDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuick3DRenderPass *
//      QQuick3DRenderOutputProvider::m_renderPass
extern "C" Q_DECL_EXPORT
QQuick3DRenderPass *ritual_get_28QQuick3DRenderOutputProvider12m_renderPass(
    QQuick3DRenderOutputProvider *self) {
  return self->m_renderPass;
}

//  writes the data member QQuick3DRenderPass *
//      QQuick3DRenderOutputProvider::m_renderPass
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DRenderOutputProvider12m_renderPass(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderPass *value) {
  self->m_renderPass = value;
}

//  reads the data member TextureSource
//      QQuick3DRenderOutputProvider::m_textureSource
extern "C" Q_DECL_EXPORT
QQuick3DRenderOutputProvider::TextureSource ritual_get_28QQuick3DRenderOutputProvider15m_textureSource(
    QQuick3DRenderOutputProvider *self) {
  return self->m_textureSource;
}

//  writes the data member TextureSource
//      QQuick3DRenderOutputProvider::m_textureSource
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DRenderOutputProvider15m_textureSource(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderOutputProvider::TextureSource value) {
  self->m_textureSource = value;
}

//  reads the data member DirtyTypeT
//      QQuick3DRenderOutputProvider::m_dirtyAttributes
extern "C" Q_DECL_EXPORT
QQuick3DRenderOutputProvider::DirtyTypeT ritual_get_28QQuick3DRenderOutputProvider17m_dirtyAttributes(
    QQuick3DRenderOutputProvider *self) {
  return self->m_dirtyAttributes;
}

//  writes the data member DirtyTypeT
//      QQuick3DRenderOutputProvider::m_dirtyAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DRenderOutputProvider17m_dirtyAttributes(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderOutputProvider::DirtyTypeT value) {
  self->m_dirtyAttributes = value;
}

//  reads the data member QString QQuick3DRenderOutputProvider::m_userPassKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QQuick3DRenderOutputProvider13m_userPassKey(
    QQuick3DRenderOutputProvider *self) {
  return new QString(self->m_userPassKey);
}

//  writes the data member QString
//      QQuick3DRenderOutputProvider::m_userPassKey
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DRenderOutputProvider13m_userPassKey(
    QQuick3DRenderOutputProvider *self,
    const QString *value) {
  self->m_userPassKey = *value;
}

//  reads the data member AttachmentSelector
//      QQuick3DRenderOutputProvider::m_attachmentSelector
extern "C" Q_DECL_EXPORT
QQuick3DRenderOutputProvider::AttachmentSelector ritual_get_28QQuick3DRenderOutputProvider20m_attachmentSelector(
    QQuick3DRenderOutputProvider *self) {
  return self->m_attachmentSelector;
}

//  writes the data member AttachmentSelector
//      QQuick3DRenderOutputProvider::m_attachmentSelector
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuick3DRenderOutputProvider20m_attachmentSelector(
    QQuick3DRenderOutputProvider *self,
    QQuick3DRenderOutputProvider::AttachmentSelector value) {
  self->m_attachmentSelector = value;
}
