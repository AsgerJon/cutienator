//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecon
//  text_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgshaderresourcemergecontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderResourceMergeContext::BlockMember::~BlockMember()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext11BlockMemberD1Ev(
    QSSGShaderResourceMergeContext::BlockMember *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGShaderResourceMergeContext::BlockMember::BlockMember()
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::BlockMember *ritual_ZN30QSSGShaderResourceMergeContext11BlockMemberC1Ev() {
  return new QSSGShaderResourceMergeContext::BlockMember();
}

//  QSSGShaderResourceMergeContext::BlockMember::BlockMember(const
//      QSSGShaderResourceMergeContext::BlockMember &other)
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::BlockMember *ritual_ZN30QSSGShaderResourceMergeContext11BlockMemberC1ERKS0_(
    const QSSGShaderResourceMergeContext::BlockMember *other) {
  return new QSSGShaderResourceMergeContext::BlockMember(*other);
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::BlockMember::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext11BlockMember4type(
    QSSGShaderResourceMergeContext::BlockMember *self) {
  return &self->type;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::BlockMember::type
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext11BlockMember4type(
    QSSGShaderResourceMergeContext::BlockMember *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::BlockMember::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext11BlockMember4name(
    QSSGShaderResourceMergeContext::BlockMember *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::BlockMember::name
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext11BlockMember4name(
    QSSGShaderResourceMergeContext::BlockMember *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QSSGRenderShaderMetadata::Uniform::Condition
//      QSSGShaderResourceMergeContext::BlockMember::conditionType
extern "C" Q_DECL_EXPORT
QSSGRenderShaderMetadata::Uniform::Condition ritual_get_30QSSGShaderResourceMergeContext11BlockMember13conditionType(
    QSSGShaderResourceMergeContext::BlockMember *self) {
  return self->conditionType;
}

//  writes the data member QSSGRenderShaderMetadata::Uniform::Condition
//      QSSGShaderResourceMergeContext::BlockMember::conditionType
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext11BlockMember13conditionType(
    QSSGShaderResourceMergeContext::BlockMember *self,
    QSSGRenderShaderMetadata::Uniform::Condition value) {
  self->conditionType = value;
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::BlockMember::conditionName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext11BlockMember13conditionName(
    QSSGShaderResourceMergeContext::BlockMember *self) {
  return &self->conditionName;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::BlockMember::conditionName
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext11BlockMember13conditionName(
    QSSGShaderResourceMergeContext::BlockMember *self,
    const QByteArray *value) {
  self->conditionName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderResourceMergeContext::BlockMember, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderResourceMergeContext_BlockMember() {
  return new QMetaType(QMetaType::fromType<QSSGShaderResourceMergeContext::BlockMember>());
}
