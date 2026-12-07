//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4engine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4engine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>

//  QV4::ExecutionEngine::ScarceResourceData::ScarceResourceData()
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine::ScarceResourceData *ritual_ZN3QV415ExecutionEngine18ScarceResourceDataC1Ev() {
  return new QV4::ExecutionEngine::ScarceResourceData();
}

//  QV4::ExecutionEngine::ScarceResourceData::ScarceResourceData(const
//      QMetaType type, const void *data)
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine::ScarceResourceData *ritual_ZN3QV415ExecutionEngine18ScarceResourceDataC1E9QMetaTypePKv(
    const QMetaType *type,
    const void *data) {
  return new QV4::ExecutionEngine::ScarceResourceData(*type, data);
}

//  QV4::ExecutionEngine::ScarceResourceData::~ScarceResourceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV415ExecutionEngine18ScarceResourceDataD1Ev(
    QV4::ExecutionEngine::ScarceResourceData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtQml/private/qintrusivelist_p.h>

//  QV4::ExecutionEngine::ScarceResourceData::ScarceResourceData(const
//      QV4::ExecutionEngine::ScarceResourceData &other)
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine::ScarceResourceData *ritual_ZN3QV415ExecutionEngine18ScarceResourceDataC1ERKS1_(
    const QV4::ExecutionEngine::ScarceResourceData *other) {
  return new QV4::ExecutionEngine::ScarceResourceData(*other);
}

//  reads the data member QVariant
//      QV4::ExecutionEngine::ScarceResourceData::data
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_3QV415ExecutionEngine18ScarceResourceData4data(
    QV4::ExecutionEngine::ScarceResourceData *self) {
  return &self->data;
}

//  writes the data member QVariant
//      QV4::ExecutionEngine::ScarceResourceData::data
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415ExecutionEngine18ScarceResourceData4data(
    QV4::ExecutionEngine::ScarceResourceData *self,
    const QVariant *value) {
  self->data = *value;
}

//  reads the data member QIntrusiveListNode
//      QV4::ExecutionEngine::ScarceResourceData::node
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_get_3QV415ExecutionEngine18ScarceResourceData4node(
    QV4::ExecutionEngine::ScarceResourceData *self) {
  return &self->node;
}

//  writes the data member QIntrusiveListNode
//      QV4::ExecutionEngine::ScarceResourceData::node
extern "C" Q_DECL_EXPORT
void ritual_set_3QV415ExecutionEngine18ScarceResourceData4node(
    QV4::ExecutionEngine::ScarceResourceData *self,
    const QIntrusiveListNode *value) {
  self->node = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QV4::ExecutionEngine::ScarceResourceData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_ExecutionEngine_ScarceResourceData() {
  return new QMetaType(QMetaType::fromType<QV4::ExecutionEngine::ScarceResourceData>());
}
