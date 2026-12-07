//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4vme_moth_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4vme_moth_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Moth::VME::ExecData::~ExecData()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth3VME8ExecDataD1Ev(QV4::Moth::VME::ExecData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Moth::VME::ExecData::ExecData()
extern "C" Q_DECL_EXPORT
QV4::Moth::VME::ExecData *ritual_ZN3QV44Moth3VME8ExecDataC1Ev() {
  return new QV4::Moth::VME::ExecData();
}

//  QV4::Moth::VME::ExecData::ExecData(const QV4::Moth::VME::ExecData &other)
extern "C" Q_DECL_EXPORT
QV4::Moth::VME::ExecData *ritual_ZN3QV44Moth3VME8ExecDataC1ERKS2_(
    const QV4::Moth::VME::ExecData *other) {
  return new QV4::Moth::VME::ExecData(*other);
}

//  reads the data member QV4::Function * QV4::Moth::VME::ExecData::function
extern "C" Q_DECL_EXPORT
QV4::Function *ritual_get_3QV44Moth3VME8ExecData8function(
    QV4::Moth::VME::ExecData *self) {
  return self->function;
}

//  writes the data member QV4::Function * QV4::Moth::VME::ExecData::function
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth3VME8ExecData8function(
    QV4::Moth::VME::ExecData *self,
    QV4::Function *value) {
  self->function = value;
}

//  reads the data member const QV4::ExecutionContext *
//      QV4::Moth::VME::ExecData::scope
extern "C" Q_DECL_EXPORT
const QV4::ExecutionContext *ritual_get_3QV44Moth3VME8ExecData5scope(
    QV4::Moth::VME::ExecData *self) {
  return self->scope;
}

//  writes the data member const QV4::ExecutionContext *
//      QV4::Moth::VME::ExecData::scope
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth3VME8ExecData5scope(
    QV4::Moth::VME::ExecData *self,
    const QV4::ExecutionContext *value) {
  self->scope = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::VME::ExecData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_VME_ExecData() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::VME::ExecData>());
}
