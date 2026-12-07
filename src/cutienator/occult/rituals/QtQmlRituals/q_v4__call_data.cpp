//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4calldata_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, instances of templates of the class: 2. Kept
//  as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4calldata_p.h>
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  int QV4::CallData::argc() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV48CallData4argcEv(const QV4::CallData *self) {
  return self->argc();
}

//  void QV4::CallData::setArgc(int argc)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48CallData7setArgcEi(QV4::CallData *self, int argc) {
  self->setArgc(argc);
}

//  ReturnedValue QV4::CallData::argument(int i) const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK3QV48CallData8argumentEi(
    const QV4::CallData *self,
    int i) {
  return self->argument(i);
}

//  int QV4::CallData::HeaderSize()
extern "C" Q_DECL_EXPORT
int ritual_ZN3QV48CallData10HeaderSizeEv() {
  return QV4::CallData::HeaderSize();
}

//  QV4::CallData::~CallData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48CallDataD1Ev(QV4::CallData *self) {
  delete self;
}

//  QV4::Value *QV4::CallData::argValues<QV4::Value>()
extern "C" Q_DECL_EXPORT
QV4::Value *ritual_ZN3QV48CallData9argValuesINS_5ValueEEEPT_v(
    QV4::CallData *self) {
  return self->argValues<QV4::Value>();
}

//  const QV4::Value *QV4::CallData::argValues<QV4::Value>() const
extern "C" Q_DECL_EXPORT
const QV4::Value *ritual_ZNK3QV48CallData9argValuesINS_5ValueEEEPKT_v(
    const QV4::CallData *self) {
  return self->argValues<QV4::Value>();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qv4staticvalue_p.h>

//  QV4::CallData::CallData()
extern "C" Q_DECL_EXPORT
QV4::CallData *ritual_ZN3QV48CallDataC1Ev() {
  return new QV4::CallData();
}

//  QV4::CallData::CallData(const QV4::CallData &other)
extern "C" Q_DECL_EXPORT
QV4::CallData *ritual_ZN3QV48CallDataC1ERKS0_(const QV4::CallData *other) {
  return new QV4::CallData(*other);
}

//  reads the data member StaticValue QV4::CallData::function
extern "C" Q_DECL_EXPORT
QV4::StaticValue *ritual_get_3QV48CallData8function(QV4::CallData *self) {
  return &self->function;
}

//  writes the data member StaticValue QV4::CallData::function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48CallData8function(
    QV4::CallData *self,
    const QV4::StaticValue *value) {
  self->function = *value;
}

//  reads the data member StaticValue QV4::CallData::context
extern "C" Q_DECL_EXPORT
QV4::StaticValue *ritual_get_3QV48CallData7context(QV4::CallData *self) {
  return &self->context;
}

//  writes the data member StaticValue QV4::CallData::context
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48CallData7context(
    QV4::CallData *self,
    const QV4::StaticValue *value) {
  self->context = *value;
}

//  reads the data member StaticValue QV4::CallData::accumulator
extern "C" Q_DECL_EXPORT
QV4::StaticValue *ritual_get_3QV48CallData11accumulator(
    QV4::CallData *self) {
  return &self->accumulator;
}

//  writes the data member StaticValue QV4::CallData::accumulator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48CallData11accumulator(
    QV4::CallData *self,
    const QV4::StaticValue *value) {
  self->accumulator = *value;
}

//  reads the data member StaticValue QV4::CallData::thisObject
extern "C" Q_DECL_EXPORT
QV4::StaticValue *ritual_get_3QV48CallData10thisObject(QV4::CallData *self) {
  return &self->thisObject;
}

//  writes the data member StaticValue QV4::CallData::thisObject
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48CallData10thisObject(
    QV4::CallData *self,
    const QV4::StaticValue *value) {
  self->thisObject = *value;
}

//  reads the data member StaticValue QV4::CallData::newTarget
extern "C" Q_DECL_EXPORT
QV4::StaticValue *ritual_get_3QV48CallData9newTarget(QV4::CallData *self) {
  return &self->newTarget;
}

//  writes the data member StaticValue QV4::CallData::newTarget
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48CallData9newTarget(
    QV4::CallData *self,
    const QV4::StaticValue *value) {
  self->newTarget = *value;
}

//  reads the data member StaticValue QV4::CallData::_argc
extern "C" Q_DECL_EXPORT
QV4::StaticValue *ritual_get_3QV48CallData5_argc(QV4::CallData *self) {
  return &self->_argc;
}

//  writes the data member StaticValue QV4::CallData::_argc
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48CallData5_argc(
    QV4::CallData *self,
    const QV4::StaticValue *value) {
  self->_argc = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::CallData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_CallData() {
  return new QMetaType(QMetaType::fromType<QV4::CallData>());
}
