//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderroot_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderroot_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderRoot::QSSGRenderRoot()
extern "C" Q_DECL_EXPORT
QSSGRenderRoot *ritual_ZN14QSSGRenderRootC1Ev() {
  return new QSSGRenderRoot();
}

//  QSSGRenderRoot::~QSSGRenderRoot()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderRootD1Ev(QSSGRenderRoot *self) {
  delete self;
}

//  bool QSSGRenderRoot::isDirty(DirtyFlag dirtyFlag) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSSGRenderRoot7isDirtyENS_9DirtyFlagE(
    const QSSGRenderRoot *self,
    QSSGRenderRoot::DirtyFlag dirtyFlag) {
  return self->isDirty(dirtyFlag);
}

//  void QSSGRenderRoot::markDirty(DirtyFlag dirtyFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderRoot9markDirtyENS_9DirtyFlagE(
    QSSGRenderRoot *self,
    QSSGRenderRoot::DirtyFlag dirtyFlag) {
  self->markDirty(dirtyFlag);
}

//  void QSSGRenderRoot::clearDirty(DirtyFlag dirtyFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderRoot10clearDirtyENS_9DirtyFlagE(
    QSSGRenderRoot *self,
    QSSGRenderRoot::DirtyFlag dirtyFlag) {
  self->clearDirty(dirtyFlag);
}

//  const std::shared_ptr<QSSGGlobalRenderNodeData>
//      &QSSGRenderRoot::globalNodeData() const
extern "C" Q_DECL_EXPORT
const std::shared_ptr<QSSGGlobalRenderNodeData> *ritual_ZNK14QSSGRenderRoot14globalNodeDataEv(
    const QSSGRenderRoot *self) {
  return &(self->globalNodeData());
}

//  void QSSGRenderRoot::setStartVersion(VersionType startVersion)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderRoot15setStartVersionEt(
    QSSGRenderRoot *self,
    QSSGRenderRoot::VersionType startVersion) {
  self->setStartVersion(startVersion);
}

//  VersionType QSSGRenderRoot::startVersion() const
extern "C" Q_DECL_EXPORT
QSSGRenderRoot::VersionType ritual_ZNK14QSSGRenderRoot12startVersionEv(
    const QSSGRenderRoot *self) {
  return self->startVersion();
}

//  QSSGRenderRoot *QSSGRenderRoot::get(QSSGRenderRoot **ref)
extern "C" Q_DECL_EXPORT
QSSGRenderRoot *ritual_ZN14QSSGRenderRoot3getEPPS_(QSSGRenderRoot **ref) {
  return QSSGRenderRoot::get(ref);
}

//  void QSSGRenderRoot::reindex()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderRoot7reindexEv(QSSGRenderRoot *self) {
  self->reindex();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGRenderRoot * QSSGRenderRoot::self
extern "C" Q_DECL_EXPORT
QSSGRenderRoot *ritual_get_14QSSGRenderRoot4self(QSSGRenderRoot *self) {
  return self->self;
}

//  writes the data member QSSGRenderRoot * QSSGRenderRoot::self
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderRoot4self(
    QSSGRenderRoot *self,
    QSSGRenderRoot *value) {
  self->self = value;
}

//  reads the data member VersionType QSSGRenderRoot::m_startVersion
extern "C" Q_DECL_EXPORT
QSSGRenderRoot::VersionType ritual_get_14QSSGRenderRoot14m_startVersion(
    QSSGRenderRoot *self) {
  return self->m_startVersion;
}

//  writes the data member VersionType QSSGRenderRoot::m_startVersion
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderRoot14m_startVersion(
    QSSGRenderRoot *self,
    QSSGRenderRoot::VersionType value) {
  self->m_startVersion = value;
}

//  reads the data member FlagT QSSGRenderRoot::m_rootDirtyFlags
extern "C" Q_DECL_EXPORT
QSSGRenderRoot::FlagT ritual_get_14QSSGRenderRoot16m_rootDirtyFlags(
    QSSGRenderRoot *self) {
  return self->m_rootDirtyFlags;
}

//  writes the data member FlagT QSSGRenderRoot::m_rootDirtyFlags
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderRoot16m_rootDirtyFlags(
    QSSGRenderRoot *self,
    QSSGRenderRoot::FlagT value) {
  self->m_rootDirtyFlags = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3DRuntimeRender/private/qssgrenderdata_p.h>

//  reads the data member std::shared_ptr<QSSGGlobalRenderNodeData>
//      QSSGRenderRoot::m_gnd
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGGlobalRenderNodeData> *ritual_get_14QSSGRenderRoot5m_gnd(
    QSSGRenderRoot *self) {
  return new std::shared_ptr<QSSGGlobalRenderNodeData>(self->m_gnd);
}

//  writes the data member std::shared_ptr<QSSGGlobalRenderNodeData>
//      QSSGRenderRoot::m_gnd
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderRoot5m_gnd(
    QSSGRenderRoot *self,
    const std::shared_ptr<QSSGGlobalRenderNodeData> *value) {
  self->m_gnd = value ? *value : std::shared_ptr<QSSGGlobalRenderNodeData>();
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGGlobalRenderNodeData *ritual_get_QSSGRenderRoot__ssp_QSSGGlobalRenderNodeData(
    std::shared_ptr<QSSGGlobalRenderNodeData> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGGlobalRenderNodeData> *ritual_share_QSSGRenderRoot__ssp_QSSGGlobalRenderNodeData(
    QSSGGlobalRenderNodeData *self) {
  return new std::shared_ptr<QSSGGlobalRenderNodeData>(self);
}

//  a std::shared_ptr<QSSGGlobalRenderNodeData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGRenderRoot__ssp_QSSGGlobalRenderNodeData(
    std::shared_ptr<QSSGGlobalRenderNodeData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderRoot, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderRoot() {
  return new QMetaType(QMetaType::fromType<QSSGRenderRoot>());
}
