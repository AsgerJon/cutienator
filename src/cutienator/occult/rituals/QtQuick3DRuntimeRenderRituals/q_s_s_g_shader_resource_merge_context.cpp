//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecon
//  text_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  void
//      QSSGShaderResourceMergeContext::registerInput(QSSGShaderGeneratorStag
//      e stage, const QByteArray &type, const QByteArray &name, bool flat)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext13registerInputE24QSSGShaderGeneratorStageRK10QByteArrayS3_b(
    QSSGShaderResourceMergeContext *self,
    QSSGShaderGeneratorStage stage,
    const QByteArray *type,
    const QByteArray *name,
    bool flat) {
  self->registerInput(stage, *type, *name, flat);
}

//  void
//      QSSGShaderResourceMergeContext::registerOutput(QSSGShaderGeneratorSta
//      ge stage, const QByteArray &type, const QByteArray &name, bool flat)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext14registerOutputE24QSSGShaderGeneratorStageRK10QByteArrayS3_b(
    QSSGShaderResourceMergeContext *self,
    QSSGShaderGeneratorStage stage,
    const QByteArray *type,
    const QByteArray *name,
    bool flat) {
  self->registerOutput(stage, *type, *name, flat);
}

//  void QSSGShaderResourceMergeContext::registerSampler(const QByteArray
//      &type, const QByteArray &name,
//      QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
//      QByteArray &conditionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext15registerSamplerERK10QByteArrayS2_N24QSSGRenderShaderMetadata7Uniform9ConditionES2_(
    QSSGShaderResourceMergeContext *self,
    const QByteArray *type,
    const QByteArray *name,
    QSSGRenderShaderMetadata::Uniform::Condition conditionType,
    const QByteArray *conditionName) {
  self->registerSampler(*type, *name, conditionType, *conditionName);
}

//  void QSSGShaderResourceMergeContext::registerImage(const QByteArray
//      &type, const QByteArray &name, const QByteArray &imgtype, const
//      QByteArray &qualifiers, QSSGRenderShaderMetadata::Uniform::Condition
//      conditionType, const QByteArray &conditionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext13registerImageERK10QByteArrayS2_S2_S2_N24QSSGRenderShaderMetadata7Uniform9ConditionES2_(
    QSSGShaderResourceMergeContext *self,
    const QByteArray *type,
    const QByteArray *name,
    const QByteArray *imgtype,
    const QByteArray *qualifiers,
    QSSGRenderShaderMetadata::Uniform::Condition conditionType,
    const QByteArray *conditionName) {
  self->registerImage(
      *type,
      *name,
      *imgtype,
      *qualifiers,
      conditionType,
      *conditionName);
}

//  void QSSGShaderResourceMergeContext::registerUniformMember(const
//      QByteArray &type, const QByteArray &name,
//      QSSGRenderShaderMetadata::Uniform::Condition conditionType, const
//      QByteArray &conditionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext21registerUniformMemberERK10QByteArrayS2_N24QSSGRenderShaderMetadata7Uniform9ConditionES2_(
    QSSGShaderResourceMergeContext *self,
    const QByteArray *type,
    const QByteArray *name,
    QSSGRenderShaderMetadata::Uniform::Condition conditionType,
    const QByteArray *conditionName) {
  self->registerUniformMember(*type, *name, conditionType, *conditionName);
}

//  QSSGShaderResourceMergeContext::~QSSGShaderResourceMergeContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContextD1Ev(
    QSSGShaderResourceMergeContext *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGShaderResourceMergeContext::QSSGShaderResourceMergeContext(const
//      QSSGShaderResourceMergeContext &other)
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext *ritual_ZN30QSSGShaderResourceMergeContextC1ERKS_(
    const QSSGShaderResourceMergeContext *other) {
  return new QSSGShaderResourceMergeContext(*other);
}

//  reads the data member int
//      QSSGShaderResourceMergeContext::m_nextFreeResourceBinding
extern "C" Q_DECL_EXPORT
int ritual_get_30QSSGShaderResourceMergeContext25m_nextFreeResourceBinding(
    QSSGShaderResourceMergeContext *self) {
  return self->m_nextFreeResourceBinding;
}

//  writes the data member int
//      QSSGShaderResourceMergeContext::m_nextFreeResourceBinding
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext25m_nextFreeResourceBinding(
    QSSGShaderResourceMergeContext *self,
    int value) {
  self->m_nextFreeResourceBinding = value;
}

//  reads the data member int
//      QSSGShaderResourceMergeContext::m_nextFreeImageBinding
extern "C" Q_DECL_EXPORT
int ritual_get_30QSSGShaderResourceMergeContext22m_nextFreeImageBinding(
    QSSGShaderResourceMergeContext *self) {
  return self->m_nextFreeImageBinding;
}

//  writes the data member int
//      QSSGShaderResourceMergeContext::m_nextFreeImageBinding
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext22m_nextFreeImageBinding(
    QSSGShaderResourceMergeContext *self,
    int value) {
  self->m_nextFreeImageBinding = value;
}

//  reads the data member int QSSGShaderResourceMergeContext::viewCount
extern "C" Q_DECL_EXPORT
int ritual_get_30QSSGShaderResourceMergeContext9viewCount(
    QSSGShaderResourceMergeContext *self) {
  return self->viewCount;
}

//  writes the data member int QSSGShaderResourceMergeContext::viewCount
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext9viewCount(
    QSSGShaderResourceMergeContext *self,
    int value) {
  self->viewCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<int, int>
//      QSSGShaderResourceMergeContext::m_nextFreeInLocation
extern "C" Q_DECL_EXPORT
QHash<int, int> *ritual_get_30QSSGShaderResourceMergeContext20m_nextFreeInLocation(
    QSSGShaderResourceMergeContext *self) {
  return &self->m_nextFreeInLocation;
}

//  writes the data member QHash<int, int>
//      QSSGShaderResourceMergeContext::m_nextFreeInLocation
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext20m_nextFreeInLocation(
    QSSGShaderResourceMergeContext *self,
    const QHash<int, int> *value) {
  self->m_nextFreeInLocation = *value;
}

//  reads the data member QHash<int, int>
//      QSSGShaderResourceMergeContext::m_nextFreeOutLocation
extern "C" Q_DECL_EXPORT
QHash<int, int> *ritual_get_30QSSGShaderResourceMergeContext21m_nextFreeOutLocation(
    QSSGShaderResourceMergeContext *self) {
  return &self->m_nextFreeOutLocation;
}

//  writes the data member QHash<int, int>
//      QSSGShaderResourceMergeContext::m_nextFreeOutLocation
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext21m_nextFreeOutLocation(
    QSSGShaderResourceMergeContext *self,
    const QHash<int, int> *value) {
  self->m_nextFreeOutLocation = *value;
}
