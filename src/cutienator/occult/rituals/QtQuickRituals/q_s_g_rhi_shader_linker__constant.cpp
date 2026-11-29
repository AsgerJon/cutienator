//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhishadereffectnode_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qsgrhishadereffectnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSGRhiShaderLinker::Constant::operator==(const Constant &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSGRhiShaderLinker8ConstanteqERKS0_(
    const QSGRhiShaderLinker::Constant *self,
    const QSGRhiShaderLinker::Constant *other) {
  return self->operator==(*other);
}

//  QSGRhiShaderLinker::Constant::~Constant()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSGRhiShaderLinker8ConstantD1Ev(
    QSGRhiShaderLinker::Constant *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  QSGRhiShaderLinker::Constant::Constant()
extern "C" Q_DECL_EXPORT
QSGRhiShaderLinker::Constant *ritual_ZN18QSGRhiShaderLinker8ConstantC1Ev() {
  return new QSGRhiShaderLinker::Constant();
}

//  QSGRhiShaderLinker::Constant::Constant(const QSGRhiShaderLinker::Constant
//      &other)
extern "C" Q_DECL_EXPORT
QSGRhiShaderLinker::Constant *ritual_ZN18QSGRhiShaderLinker8ConstantC1ERKS0_(
    const QSGRhiShaderLinker::Constant *other) {
  return new QSGRhiShaderLinker::Constant(*other);
}

//  reads the data member uint QSGRhiShaderLinker::Constant::size
extern "C" Q_DECL_EXPORT
uint ritual_get_18QSGRhiShaderLinker8Constant4size(
    QSGRhiShaderLinker::Constant *self) {
  return self->size;
}

//  writes the data member uint QSGRhiShaderLinker::Constant::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiShaderLinker8Constant4size(
    QSGRhiShaderLinker::Constant *self,
    uint value) {
  self->size = value;
}

//  reads the data member QSGShaderEffectNode::VariableData::SpecialType
//      QSGRhiShaderLinker::Constant::specialType
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::VariableData::SpecialType ritual_get_18QSGRhiShaderLinker8Constant11specialType(
    QSGRhiShaderLinker::Constant *self) {
  return self->specialType;
}

//  writes the data member QSGShaderEffectNode::VariableData::SpecialType
//      QSGRhiShaderLinker::Constant::specialType
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiShaderLinker8Constant11specialType(
    QSGRhiShaderLinker::Constant *self,
    QSGShaderEffectNode::VariableData::SpecialType value) {
  self->specialType = value;
}

//  reads the data member QVariant QSGRhiShaderLinker::Constant::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18QSGRhiShaderLinker8Constant5value(
    QSGRhiShaderLinker::Constant *self) {
  return &self->value;
}

//  writes the data member QVariant QSGRhiShaderLinker::Constant::value
extern "C" Q_DECL_EXPORT
void ritual_set_18QSGRhiShaderLinker8Constant5value(
    QSGRhiShaderLinker::Constant *self,
    const QVariant *value) {
  self->value = *value;
}
