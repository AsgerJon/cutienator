//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshadernode_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshadernode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  Qt3DRender::QShaderNode::Rule::Rule(const QByteArray &substitution, const
//      QByteArrayList &headerSnippets)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode::Rule *ritual_ZN10Qt3DRender11QShaderNode4RuleC1ERK10QByteArrayRK5QListIS2_E(
    const QByteArray *substitution,
    const QList<QByteArray> *headerSnippets) {
  return new Qt3DRender::QShaderNode::Rule(*substitution, *headerSnippets);
}

//  Qt3DRender::QShaderNode::Rule::~Rule()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QShaderNode4RuleD1Ev(
    Qt3DRender::QShaderNode::Rule *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QShaderNode::Rule::Rule(const Qt3DRender::QShaderNode::Rule
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderNode::Rule *ritual_ZN10Qt3DRender11QShaderNode4RuleC1ERKS1_(
    const Qt3DRender::QShaderNode::Rule *other) {
  return new Qt3DRender::QShaderNode::Rule(*other);
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderNode::Rule::substitution
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender11QShaderNode4Rule12substitution(
    Qt3DRender::QShaderNode::Rule *self) {
  return &self->substitution;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderNode::Rule::substitution
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender11QShaderNode4Rule12substitution(
    Qt3DRender::QShaderNode::Rule *self,
    const QByteArray *value) {
  self->substitution = *value;
}

//  reads the data member QByteArrayList
//      Qt3DRender::QShaderNode::Rule::headerSnippets
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_10Qt3DRender11QShaderNode4Rule14headerSnippets(
    Qt3DRender::QShaderNode::Rule *self) {
  return &self->headerSnippets;
}

//  writes the data member QByteArrayList
//      Qt3DRender::QShaderNode::Rule::headerSnippets
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender11QShaderNode4Rule14headerSnippets(
    Qt3DRender::QShaderNode::Rule *self,
    const QList<QByteArray> *value) {
  self->headerSnippets = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderNode::Rule, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderNode_Rule() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderNode::Rule>());
}
