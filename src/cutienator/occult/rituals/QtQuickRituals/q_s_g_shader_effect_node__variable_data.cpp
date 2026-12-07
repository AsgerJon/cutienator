//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGShaderEffectNode::VariableData::~VariableData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSGShaderEffectNode12VariableDataD1Ev(
    QSGShaderEffectNode::VariableData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QSGShaderEffectNode::VariableData::VariableData()
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::VariableData *ritual_ZN19QSGShaderEffectNode12VariableDataC1Ev() {
  return new QSGShaderEffectNode::VariableData();
}

//  QSGShaderEffectNode::VariableData::VariableData(const
//      QSGShaderEffectNode::VariableData &other)
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::VariableData *ritual_ZN19QSGShaderEffectNode12VariableDataC1ERKS0_(
    const QSGShaderEffectNode::VariableData *other) {
  return new QSGShaderEffectNode::VariableData(*other);
}

//  reads the data member QVariant QSGShaderEffectNode::VariableData::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_19QSGShaderEffectNode12VariableData5value(
    QSGShaderEffectNode::VariableData *self) {
  return &self->value;
}

//  writes the data member QVariant QSGShaderEffectNode::VariableData::value
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode12VariableData5value(
    QSGShaderEffectNode::VariableData *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member SpecialType
//      QSGShaderEffectNode::VariableData::specialType
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::VariableData::SpecialType ritual_get_19QSGShaderEffectNode12VariableData11specialType(
    QSGShaderEffectNode::VariableData *self) {
  return self->specialType;
}

//  writes the data member SpecialType
//      QSGShaderEffectNode::VariableData::specialType
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode12VariableData11specialType(
    QSGShaderEffectNode::VariableData *self,
    QSGShaderEffectNode::VariableData::SpecialType value) {
  self->specialType = value;
}

//  reads the data member int
//      QSGShaderEffectNode::VariableData::propertyIndex
extern "C" Q_DECL_EXPORT
int ritual_get_19QSGShaderEffectNode12VariableData13propertyIndex(
    QSGShaderEffectNode::VariableData *self) {
  return self->propertyIndex;
}

//  writes the data member int
//      QSGShaderEffectNode::VariableData::propertyIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19QSGShaderEffectNode12VariableData13propertyIndex(
    QSGShaderEffectNode::VariableData *self,
    int value) {
  self->propertyIndex = value;
}

//  QList<QSGShaderEffectNode::VariableData>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGShaderEffectNode::VariableData> *ritual_list_make_QSGShaderEffectNode__VariableData() {
  return new QList<QSGShaderEffectNode::VariableData>();
}

//  void QList<QSGShaderEffectNode::VariableData>::append(const
//      QSGShaderEffectNode::VariableData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGShaderEffectNode__VariableData(
    QList<QSGShaderEffectNode::VariableData> *self,
    const QSGShaderEffectNode::VariableData *element) {
  self->append(*element);
}

//  qsizetype QList<QSGShaderEffectNode::VariableData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGShaderEffectNode__VariableData(
    const QList<QSGShaderEffectNode::VariableData> *self) {
  return self->size();
}

//  const QSGShaderEffectNode::VariableData
//      &QList<QSGShaderEffectNode::VariableData>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSGShaderEffectNode::VariableData *ritual_list_at_QSGShaderEffectNode__VariableData(
    const QList<QSGShaderEffectNode::VariableData> *self,
    long long index) {
  return new QSGShaderEffectNode::VariableData(self->at(index));
}

//  QList<QSGShaderEffectNode::VariableData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGShaderEffectNode__VariableData(
    QList<QSGShaderEffectNode::VariableData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGShaderEffectNode::VariableData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGShaderEffectNode_VariableData() {
  return new QMetaType(QMetaType::fromType<QSGShaderEffectNode::VariableData>());
}

//  the QMetaType of QList<QSGShaderEffectNode::VariableData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGShaderEffectNode__VariableData() {
  return new QMetaType(QMetaType::fromType<QList<QSGShaderEffectNode::VariableData>>());
}

//  the QMetaSequence of QList<QSGShaderEffectNode::VariableData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGShaderEffectNode__VariableData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGShaderEffectNode::VariableData>>());
}
