//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssguserrenderpassmanager_
//  p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssguserrenderpassmanager_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderuserpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <memory>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#include <QtCore/qvariant.h>
#include <QtGui/private/qrhi_p.h>
#include <QtQuick3DUtils/private/qquick3dprofiler_p.h>
#include <QtQuick3DUtils/private/qssgmesh_p.h>
#include <QtQuick3DUtils/private/qssgassert_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderableimage_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendermesh_p.h>
#include <QtQuick3DRuntimeRender/private/qssguserrenderpassmanager_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtQuick3DUtils/private/qssgassert_p.h>
#include <QtGui/qquaternion.h>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/qssgrhicontext.cpp, line 1841, as _ZN26QSSGRhiRenderableTextureV2D1Ev
inline QSSGRhiRenderableTextureV2::~QSSGRhiRenderableTextureV2()
{
    for (auto &tex : textures)
        tex->invalidate();
}
//  -----------------------------------------------------------------------

//  QSSGUserRenderPassManager::QSSGUserRenderPassManager(Private a0)
extern "C" Q_DECL_EXPORT
QSSGUserRenderPassManager *ritual_ZN25QSSGUserRenderPassManagerC1ENS_7PrivateE(
    QSSGUserRenderPassManager::Private a0) {
  return new QSSGUserRenderPassManager(a0);
}

//  QSSGUserRenderPassManager::~QSSGUserRenderPassManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManagerD1Ev(
    QSSGUserRenderPassManager *self) {
  delete self;
}

//  std::shared_ptr<QSSGUserRenderPassManager>
//      QSSGUserRenderPassManager::create()
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGUserRenderPassManager> *ritual_ZN25QSSGUserRenderPassManager6createEv() {
  return new std::shared_ptr<QSSGUserRenderPassManager>(
      QSSGUserRenderPassManager::create());
}

//  void QSSGUserRenderPassManager::scheduleUserPass(QSSGRenderUserPass
//      *userPasses)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager16scheduleUserPassEP18QSSGRenderUserPass(
    QSSGUserRenderPassManager *self,
    QSSGRenderUserPass *userPasses) {
  self->scheduleUserPass(userPasses);
}

//  void QSSGUserRenderPassManager::unscheduleUserPass(const
//      QSSGRenderUserPass *userPasses)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager18unscheduleUserPassEPK18QSSGRenderUserPass(
    QSSGUserRenderPassManager *self,
    const QSSGRenderUserPass *userPasses) {
  self->unscheduleUserPass(userPasses);
}

//  QSSGRhiRenderableTextureV2Ptr
//      QSSGUserRenderPassManager::getOrCreateRenderableTexture(const
//      QSSGRenderUserPass &userPass)
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTextureV2Ptr *ritual_ZN25QSSGUserRenderPassManager28getOrCreateRenderableTextureERK18QSSGRenderUserPass(
    QSSGUserRenderPassManager *self,
    const QSSGRenderUserPass *userPass) {
  return new QSSGRhiRenderableTextureV2Ptr(
      self->getOrCreateRenderableTexture(
          *userPass));
}

//  QSSGRhiRenderableTextureV2Ptr
//      QSSGUserRenderPassManager::getUserPassTexureResult(const
//      QSSGRenderUserPass &userPass) const
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTextureV2Ptr *ritual_ZNK25QSSGUserRenderPassManager23getUserPassTexureResultERK18QSSGRenderUserPass(
    const QSSGUserRenderPassManager *self,
    const QSSGRenderUserPass *userPass) {
  return new QSSGRhiRenderableTextureV2Ptr(
      self->getUserPassTexureResult(
          *userPass));
}

//  void QSSGUserRenderPassManager::updateUserPassOrder(bool forceUpdate)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager19updateUserPassOrderEb(
    QSSGUserRenderPassManager *self,
    bool forceUpdate) {
  self->updateUserPassOrder(forceUpdate);
}

//  const UserPassSet &QSSGUserRenderPassManager::scheduledUserPasses() const
extern "C" Q_DECL_EXPORT
QList<QSSGRenderUserPass *> *ritual_ZNK25QSSGUserRenderPassManager19scheduledUserPassesEv(
    const QSSGUserRenderPassManager *self) {
  return new QList<QSSGRenderUserPass *>(self->scheduledUserPasses());
}

//  void QSSGUserRenderPassManager::releaseAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager10releaseAllEv(
    QSSGUserRenderPassManager *self) {
  self->releaseAll();
}

//  void
//      QSSGUserRenderPassManager::unregisterManagedTexture(QSSGManagedRhiTex
//      ture *textureWrapper)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager24unregisterManagedTextureEP21QSSGManagedRhiTexture(
    QSSGUserRenderPassManager *self,
    QSSGManagedRhiTexture *textureWrapper) {
  self->unregisterManagedTexture(textureWrapper);
}

//  void
//      QSSGUserRenderPassManager::registerManagedTexture(QSSGManagedRhiTextu
//      re *textureWrapper)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager22registerManagedTextureEP21QSSGManagedRhiTexture(
    QSSGUserRenderPassManager *self,
    QSSGManagedRhiTexture *textureWrapper) {
  self->registerManagedTexture(textureWrapper);
}

//  size_t QSSGUserRenderPassManager::maxUserPassSlots()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN25QSSGUserRenderPassManager16maxUserPassSlotsEv() {
  return QSSGUserRenderPassManager::maxUserPassSlots();
}

//  qsizetype QSSGUserRenderPassManager::acquireUserPassSlot()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN25QSSGUserRenderPassManager19acquireUserPassSlotEv(
    QSSGUserRenderPassManager *self) {
  return self->acquireUserPassSlot();
}

//  void QSSGUserRenderPassManager::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager13resetForFrameEv(
    QSSGUserRenderPassManager *self) {
  self->resetForFrame();
}

//  bool QSSGUserRenderPassManager::derefTexture(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QSSGUserRenderPassManager12derefTextureEP11QRhiTexture(
    QSSGUserRenderPassManager *self,
    QRhiTexture *texture) {
  return self->derefTexture(texture);
}

//  void QSSGUserRenderPassManager::refTexture(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager10refTextureEP11QRhiTexture(
    QSSGUserRenderPassManager *self,
    QRhiTexture *texture) {
  self->refTexture(texture);
}

//  bool QSSGUserRenderPassManager::derefTexture(const
//      std::unique_ptr<QRhiTexture> &texture)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QSSGUserRenderPassManager12derefTextureERKSt10unique_ptrI11QRhiTextureSt14default_deleteIS1_EE(
    QSSGUserRenderPassManager *self,
    const std::unique_ptr<QRhiTexture> *texture) {
  return self->derefTexture(*texture);
}

//  void QSSGUserRenderPassManager::refTexture(const
//      std::unique_ptr<QRhiTexture> &texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSSGUserRenderPassManager10refTextureERKSt10unique_ptrI11QRhiTextureSt14default_deleteIS1_EE(
    QSSGUserRenderPassManager *self,
    const std::unique_ptr<QRhiTexture> *texture) {
  self->refTexture(*texture);
}

//  a std::shared_ptr<QSSGUserRenderPassManager> a ritual of
//      QSSGUserRenderPassManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGUserRenderPassManager__std_shared_ptr_QSSGUserRenderPassManager(
    std::shared_ptr<QSSGUserRenderPassManager> *self) {
  delete self;
}

//  a QSSGRhiRenderableTextureV2Ptr a ritual of QSSGUserRenderPassManager
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGUserRenderPassManager__QSSGRhiRenderableTextureV2Ptr(
    QSSGRhiRenderableTextureV2Ptr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member UserPassSet
//      QSSGUserRenderPassManager::m_scheduledUserPasses
extern "C" Q_DECL_EXPORT
QList<QSSGRenderUserPass *> *ritual_get_25QSSGUserRenderPassManager21m_scheduledUserPasses(
    QSSGUserRenderPassManager *self) {
  return &self->m_scheduledUserPasses;
}

//  writes the data member UserPassSet
//      QSSGUserRenderPassManager::m_scheduledUserPasses
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGUserRenderPassManager21m_scheduledUserPasses(
    QSSGUserRenderPassManager *self,
    const QList<QSSGRenderUserPass *> *value) {
  self->m_scheduledUserPasses = *value;
}

//  reads the data member size_t
//      QSSGUserRenderPassManager::m_userPassSlotsUsed
extern "C" Q_DECL_EXPORT
size_t ritual_get_25QSSGUserRenderPassManager19m_userPassSlotsUsed(
    QSSGUserRenderPassManager *self) {
  return self->m_userPassSlotsUsed;
}

//  writes the data member size_t
//      QSSGUserRenderPassManager::m_userPassSlotsUsed
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGUserRenderPassManager19m_userPassSlotsUsed(
    QSSGUserRenderPassManager *self,
    size_t value) {
  self->m_userPassSlotsUsed = value;
}

//  reads the data member bool QSSGUserRenderPassManager::m_passlistDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_25QSSGUserRenderPassManager15m_passlistDirty(
    QSSGUserRenderPassManager *self) {
  return self->m_passlistDirty;
}

//  writes the data member bool QSSGUserRenderPassManager::m_passlistDirty
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGUserRenderPassManager15m_passlistDirty(
    QSSGUserRenderPassManager *self,
    bool value) {
  self->m_passlistDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>

//  reads the data member DeferredReleaseTextures
//      QSSGUserRenderPassManager::m_deferredReleaseTextures
extern "C" Q_DECL_EXPORT
QSet<QRhiTexture *> *ritual_get_25QSSGUserRenderPassManager25m_deferredReleaseTextures(
    QSSGUserRenderPassManager *self) {
  return &self->m_deferredReleaseTextures;
}

//  writes the data member DeferredReleaseTextures
//      QSSGUserRenderPassManager::m_deferredReleaseTextures
extern "C" Q_DECL_EXPORT
void ritual_set_25QSSGUserRenderPassManager25m_deferredReleaseTextures(
    QSSGUserRenderPassManager *self,
    const QSet<QRhiTexture *> *value) {
  self->m_deferredReleaseTextures = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>

//  a std::shared_ptr<QSSGUserRenderPassManager> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGUserRenderPassManager *ritual_get_QSSGUserRenderPassManager__ssp_QSSGUserRenderPassManager(
    std::shared_ptr<QSSGUserRenderPassManager> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGUserRenderPassManager> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGUserRenderPassManager> *ritual_share_QSSGUserRenderPassManager__ssp_QSSGUserRenderPassManager(
    QSSGUserRenderPassManager *self) {
  return new std::shared_ptr<QSSGUserRenderPassManager>(self);
}

//  a std::shared_ptr<QSSGUserRenderPassManager> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGUserRenderPassManager__ssp_QSSGUserRenderPassManager(
    std::shared_ptr<QSSGUserRenderPassManager> *self) {
  delete self;
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTextureV2 *ritual_get_QSSGUserRenderPassManager__ssp_QSSGRhiRenderableTextureV2(
    std::shared_ptr<QSSGRhiRenderableTextureV2> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGRhiRenderableTextureV2> *ritual_share_QSSGUserRenderPassManager__ssp_QSSGRhiRenderableTextureV2(
    QSSGRhiRenderableTextureV2 *self) {
  return new std::shared_ptr<QSSGRhiRenderableTextureV2>(self);
}

//  a std::shared_ptr<QSSGRhiRenderableTextureV2> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGUserRenderPassManager__ssp_QSSGRhiRenderableTextureV2(
    std::shared_ptr<QSSGRhiRenderableTextureV2> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGUserRenderPassManager, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGUserRenderPassManager() {
  return new QMetaType(QMetaType::fromType<QSSGUserRenderPassManager>());
}
