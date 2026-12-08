//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSubRenderPass::QSSGSubRenderPass()
extern "C" Q_DECL_EXPORT
QSSGSubRenderPass *ritual_ZN17QSSGSubRenderPassC1Ev() {
  return new QSSGSubRenderPass();
}

//  void QSSGSubRenderPass::setSubPass(QSSGResourceId userPassId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGSubRenderPass10setSubPassE14QSSGResourceId(
    QSSGSubRenderPass *self,
    QSSGResourceId userPassId) {
  self->setSubPass(userPassId);
}

//  void QSSGSubRenderPass::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QSSGSubRenderPass8addDebugER6QDebug(
    const QSSGSubRenderPass *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGSubRenderPass::~QSSGSubRenderPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSSGSubRenderPassD1Ev(QSSGSubRenderPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSubRenderPass::QSSGSubRenderPass(const QSSGSubRenderPass &other)
extern "C" Q_DECL_EXPORT
QSSGSubRenderPass *ritual_ZN17QSSGSubRenderPassC1ERKS_(
    const QSSGSubRenderPass *other) {
  return new QSSGSubRenderPass(*other);
}

//  reads the data member QSSGResourceId QSSGSubRenderPass::m_userPassId
extern "C" Q_DECL_EXPORT
QSSGResourceId ritual_get_17QSSGSubRenderPass12m_userPassId(
    QSSGSubRenderPass *self) {
  return self->m_userPassId;
}

//  writes the data member QSSGResourceId QSSGSubRenderPass::m_userPassId
extern "C" Q_DECL_EXPORT
void ritual_set_17QSSGSubRenderPass12m_userPassId(
    QSSGSubRenderPass *self,
    QSSGResourceId value) {
  self->m_userPassId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSubRenderPass, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSubRenderPass() {
  return new QMetaType(QMetaType::fromType<QSSGSubRenderPass>());
}
