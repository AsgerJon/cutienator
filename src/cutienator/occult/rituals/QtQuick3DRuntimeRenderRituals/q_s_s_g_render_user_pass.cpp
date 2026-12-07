//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderuserpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderuserpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderUserPass::QSSGRenderUserPass()
extern "C" Q_DECL_EXPORT
QSSGRenderUserPass *ritual_ZN18QSSGRenderUserPassC1Ev() {
  return new QSSGRenderUserPass();
}

//  QSSGRenderUserPass::~QSSGRenderUserPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderUserPassD1Ev(QSSGRenderUserPass *self) {
  delete self;
}

//  bool QSSGRenderUserPass::isDirty(DirtyFlag flag) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSSGRenderUserPass7isDirtyENS_9DirtyFlagE(
    const QSSGRenderUserPass *self,
    QSSGRenderUserPass::DirtyFlag flag) {
  return self->isDirty(flag);
}

//  void QSSGRenderUserPass::markDirty(DirtyFlag flag)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderUserPass9markDirtyENS_9DirtyFlagE(
    QSSGRenderUserPass *self,
    QSSGRenderUserPass::DirtyFlag flag) {
  self->markDirty(flag);
}

//  void QSSGRenderUserPass::clearDirty(DirtyFlag flag)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderUserPass10clearDirtyENS_9DirtyFlagE(
    QSSGRenderUserPass *self,
    QSSGRenderUserPass::DirtyFlag flag) {
  self->clearDirty(flag);
}

//  bool QSSGRenderUserPass::isReady() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSSGRenderUserPass7isReadyEv(
    const QSSGRenderUserPass *self) {
  return self->isReady();
}

//  void QSSGRenderUserPass::finalizeShaders(const QSSGRenderContextInterface
//      &ctx)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderUserPass15finalizeShadersERK26QSSGRenderContextInterface(
    QSSGRenderUserPass *self,
    const QSSGRenderContextInterface *ctx) {
  self->finalizeShaders(*ctx);
}

//  void QSSGRenderUserPass::setDependencyIndex(quint32 index)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderUserPass18setDependencyIndexEj(
    QSSGRenderUserPass *self,
    quint32 index) {
  self->setDependencyIndex(index);
}

//  void QSSGRenderUserPass::resetCommands()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSSGRenderUserPass13resetCommandsEv(
    QSSGRenderUserPass *self) {
  self->resetCommands();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtQuick3DRuntimeRender/private/qssgrendershadercache_p.h>
#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qlist.h>

//  reads the data member QVector<QSSGCommand *> QSSGRenderUserPass::commands
extern "C" Q_DECL_EXPORT
QList<QSSGCommand *> *ritual_get_18QSSGRenderUserPass8commands(
    QSSGRenderUserPass *self) {
  return &self->commands;
}

//  writes the data member QVector<QSSGCommand *>
//      QSSGRenderUserPass::commands
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass8commands(
    QSSGRenderUserPass *self,
    const QList<QSSGCommand *> *value) {
  self->commands = *value;
}

//  reads the data member QString QSSGRenderUserPass::key
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QSSGRenderUserPass3key(QSSGRenderUserPass *self) {
  return new QString(self->key);
}

//  writes the data member QString QSSGRenderUserPass::key
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass3key(
    QSSGRenderUserPass *self,
    const QString *value) {
  self->key = *value;
}

//  reads the data member QColor QSSGRenderUserPass::clearColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_18QSSGRenderUserPass10clearColor(
    QSSGRenderUserPass *self) {
  return &self->clearColor;
}

//  writes the data member QColor QSSGRenderUserPass::clearColor
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass10clearColor(
    QSSGRenderUserPass *self,
    const QColor *value) {
  self->clearColor = *value;
}

//  reads the data member QRhiTextureRenderTarget::Flags
//      QSSGRenderUserPass::renderTargetFlags
extern "C" Q_DECL_EXPORT
int ritual_get_18QSSGRenderUserPass17renderTargetFlags(
    QSSGRenderUserPass *self) {
  return static_cast<int>(self->renderTargetFlags.toInt());
}

//  writes the data member QRhiTextureRenderTarget::Flags
//      QSSGRenderUserPass::renderTargetFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass17renderTargetFlags(
    QSSGRenderUserPass *self,
    int value) {
  self->renderTargetFlags = QFlags<QRhiTextureRenderTarget::Flag>::fromInt(value);
}

//  reads the data member MaterialModes QSSGRenderUserPass::materialMode
extern "C" Q_DECL_EXPORT
QSSGRenderUserPass::MaterialModes ritual_get_18QSSGRenderUserPass12materialMode(
    QSSGRenderUserPass *self) {
  return self->materialMode;
}

//  writes the data member MaterialModes QSSGRenderUserPass::materialMode
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass12materialMode(
    QSSGRenderUserPass *self,
    QSSGRenderUserPass::MaterialModes value) {
  self->materialMode = value;
}

//  reads the data member QSSGRenderGraphObject *
//      QSSGRenderUserPass::overrideMaterial
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_get_18QSSGRenderUserPass16overrideMaterial(
    QSSGRenderUserPass *self) {
  return self->overrideMaterial;
}

//  writes the data member QSSGRenderGraphObject *
//      QSSGRenderUserPass::overrideMaterial
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass16overrideMaterial(
    QSSGRenderUserPass *self,
    QSSGRenderGraphObject *value) {
  self->overrideMaterial = value;
}

//  reads the data member QSSGUserShaderAugmentation
//      QSSGRenderUserPass::shaderAugmentation
extern "C" Q_DECL_EXPORT
QSSGUserShaderAugmentation *ritual_get_18QSSGRenderUserPass18shaderAugmentation(
    QSSGRenderUserPass *self) {
  return &self->shaderAugmentation;
}

//  writes the data member QSSGUserShaderAugmentation
//      QSSGRenderUserPass::shaderAugmentation
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass18shaderAugmentation(
    QSSGRenderUserPass *self,
    const QSSGUserShaderAugmentation *value) {
  self->shaderAugmentation = *value;
}

//  reads the data member QRhiDepthStencilClearValue
//      QSSGRenderUserPass::depthStencilClearValue
extern "C" Q_DECL_EXPORT
QRhiDepthStencilClearValue *ritual_get_18QSSGRenderUserPass22depthStencilClearValue(
    QSSGRenderUserPass *self) {
  return &self->depthStencilClearValue;
}

//  writes the data member QRhiDepthStencilClearValue
//      QSSGRenderUserPass::depthStencilClearValue
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass22depthStencilClearValue(
    QSSGRenderUserPass *self,
    const QRhiDepthStencilClearValue *value) {
  self->depthStencilClearValue = *value;
}

//  reads the data member PassModes QSSGRenderUserPass::passMode
extern "C" Q_DECL_EXPORT
QSSGRenderUserPass::PassModes ritual_get_18QSSGRenderUserPass8passMode(
    QSSGRenderUserPass *self) {
  return self->passMode;
}

//  writes the data member PassModes QSSGRenderUserPass::passMode
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass8passMode(
    QSSGRenderUserPass *self,
    QSSGRenderUserPass::PassModes value) {
  self->passMode = value;
}

//  reads the data member Role QSSGRenderUserPass::role
extern "C" Q_DECL_EXPORT
QSSGRenderUserPass::Role ritual_get_18QSSGRenderUserPass4role(
    QSSGRenderUserPass *self) {
  return self->role;
}

//  writes the data member Role QSSGRenderUserPass::role
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass4role(
    QSSGRenderUserPass *self,
    QSSGRenderUserPass::Role value) {
  self->role = value;
}

//  reads the data member FlagT QSSGRenderUserPass::m_dirtyFlags
extern "C" Q_DECL_EXPORT
QSSGRenderUserPass::FlagT ritual_get_18QSSGRenderUserPass12m_dirtyFlags(
    QSSGRenderUserPass *self) {
  return self->m_dirtyFlags;
}

//  writes the data member FlagT QSSGRenderUserPass::m_dirtyFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass12m_dirtyFlags(
    QSSGRenderUserPass *self,
    QSSGRenderUserPass::FlagT value) {
  self->m_dirtyFlags = value;
}

//  reads the data member State QSSGRenderUserPass::m_state
extern "C" Q_DECL_EXPORT
QSSGRenderUserPass::State ritual_get_18QSSGRenderUserPass7m_state(
    QSSGRenderUserPass *self) {
  return self->m_state;
}

//  writes the data member State QSSGRenderUserPass::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass7m_state(
    QSSGRenderUserPass *self,
    QSSGRenderUserPass::State value) {
  self->m_state = value;
}

//  reads the data member quint32 QSSGRenderUserPass::m_dependencyIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18QSSGRenderUserPass17m_dependencyIndex(
    QSSGRenderUserPass *self) {
  return self->m_dependencyIndex;
}

//  writes the data member quint32 QSSGRenderUserPass::m_dependencyIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QSSGRenderUserPass17m_dependencyIndex(
    QSSGRenderUserPass *self,
    quint32 value) {
  self->m_dependencyIndex = value;
}

//  QList<QSSGRenderUserPass *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderUserPass *> *ritual_list_make_QSSGRenderUserPass_ptr() {
  return new QList<QSSGRenderUserPass *>();
}

//  void QList<QSSGRenderUserPass *>::append(const QSSGRenderUserPass *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderUserPass_ptr(
    QList<QSSGRenderUserPass *> *self,
    QSSGRenderUserPass *element) {
  self->append(element);
}

//  qsizetype QList<QSSGRenderUserPass *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderUserPass_ptr(
    const QList<QSSGRenderUserPass *> *self) {
  return self->size();
}

//  const QSSGRenderUserPass * &QList<QSSGRenderUserPass *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSSGRenderUserPass *ritual_list_at_QSSGRenderUserPass_ptr(
    const QList<QSSGRenderUserPass *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSSGRenderUserPass *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderUserPass_ptr(
    QList<QSSGRenderUserPass *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderUserPass, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderUserPass() {
  return new QMetaType(QMetaType::fromType<QSSGRenderUserPass>());
}

//  the QMetaType of QList<QSSGRenderUserPass *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderUserPass_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderUserPass *>>());
}

//  the QMetaSequence of QList<QSSGRenderUserPass *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderUserPass_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderUserPass *>>());
}
