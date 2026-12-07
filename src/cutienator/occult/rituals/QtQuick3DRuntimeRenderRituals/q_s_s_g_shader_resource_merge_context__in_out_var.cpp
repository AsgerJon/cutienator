//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgshaderresourcemergecon
//  text_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgshaderresourcemergecontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGShaderResourceMergeContext::InOutVar::~InOutVar()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QSSGShaderResourceMergeContext8InOutVarD1Ev(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QSSGShaderResourceMergeContext::InOutVar::InOutVar()
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::InOutVar *ritual_ZN30QSSGShaderResourceMergeContext8InOutVarC1Ev() {
  return new QSSGShaderResourceMergeContext::InOutVar();
}

//  QSSGShaderResourceMergeContext::InOutVar::InOutVar(const
//      QSSGShaderResourceMergeContext::InOutVar &other)
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext::InOutVar *ritual_ZN30QSSGShaderResourceMergeContext8InOutVarC1ERKS0_(
    const QSSGShaderResourceMergeContext::InOutVar *other) {
  return new QSSGShaderResourceMergeContext::InOutVar(*other);
}

//  reads the data member QSSGShaderGeneratorStageFlags
//      QSSGShaderResourceMergeContext::InOutVar::stageOutputFrom
extern "C" Q_DECL_EXPORT
int ritual_get_30QSSGShaderResourceMergeContext8InOutVar15stageOutputFrom(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  return static_cast<int>(self->stageOutputFrom.toInt());
}

//  writes the data member QSSGShaderGeneratorStageFlags
//      QSSGShaderResourceMergeContext::InOutVar::stageOutputFrom
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext8InOutVar15stageOutputFrom(
    QSSGShaderResourceMergeContext::InOutVar *self,
    int value) {
  self->stageOutputFrom = QFlags<QSSGShaderGeneratorStage>::fromInt(value);
}

//  reads the data member QSSGShaderGeneratorStageFlags
//      QSSGShaderResourceMergeContext::InOutVar::stagesInputIn
extern "C" Q_DECL_EXPORT
int ritual_get_30QSSGShaderResourceMergeContext8InOutVar13stagesInputIn(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  return static_cast<int>(self->stagesInputIn.toInt());
}

//  writes the data member QSSGShaderGeneratorStageFlags
//      QSSGShaderResourceMergeContext::InOutVar::stagesInputIn
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext8InOutVar13stagesInputIn(
    QSSGShaderResourceMergeContext::InOutVar *self,
    int value) {
  self->stagesInputIn = QFlags<QSSGShaderGeneratorStage>::fromInt(value);
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::InOutVar::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext8InOutVar4type(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  return &self->type;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::InOutVar::type
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext8InOutVar4type(
    QSSGShaderResourceMergeContext::InOutVar *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member QByteArray
//      QSSGShaderResourceMergeContext::InOutVar::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_30QSSGShaderResourceMergeContext8InOutVar4name(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  return &self->name;
}

//  writes the data member QByteArray
//      QSSGShaderResourceMergeContext::InOutVar::name
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext8InOutVar4name(
    QSSGShaderResourceMergeContext::InOutVar *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member int
//      QSSGShaderResourceMergeContext::InOutVar::location
extern "C" Q_DECL_EXPORT
int ritual_get_30QSSGShaderResourceMergeContext8InOutVar8location(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  return self->location;
}

//  writes the data member int
//      QSSGShaderResourceMergeContext::InOutVar::location
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext8InOutVar8location(
    QSSGShaderResourceMergeContext::InOutVar *self,
    int value) {
  self->location = value;
}

//  reads the data member bool
//      QSSGShaderResourceMergeContext::InOutVar::output
extern "C" Q_DECL_EXPORT
bool ritual_get_30QSSGShaderResourceMergeContext8InOutVar6output(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  return self->output;
}

//  writes the data member bool
//      QSSGShaderResourceMergeContext::InOutVar::output
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext8InOutVar6output(
    QSSGShaderResourceMergeContext::InOutVar *self,
    bool value) {
  self->output = value;
}

//  reads the data member bool QSSGShaderResourceMergeContext::InOutVar::flat
extern "C" Q_DECL_EXPORT
bool ritual_get_30QSSGShaderResourceMergeContext8InOutVar4flat(
    QSSGShaderResourceMergeContext::InOutVar *self) {
  return self->flat;
}

//  writes the data member bool
//      QSSGShaderResourceMergeContext::InOutVar::flat
extern "C" Q_DECL_EXPORT
void ritual_set_30QSSGShaderResourceMergeContext8InOutVar4flat(
    QSSGShaderResourceMergeContext::InOutVar *self,
    bool value) {
  self->flat = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGShaderResourceMergeContext::InOutVar, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGShaderResourceMergeContext_InOutVar() {
  return new QMetaType(QMetaType::fromType<QSSGShaderResourceMergeContext::InOutVar>());
}
