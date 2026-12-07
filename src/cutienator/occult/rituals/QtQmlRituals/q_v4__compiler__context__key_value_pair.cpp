//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Context::KeyValuePair::KeyValuePair()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::KeyValuePair *ritual_ZN3QV48Compiler7Context12KeyValuePairC1Ev() {
  return new QV4::Compiler::Context::KeyValuePair();
}

//  QV4::Compiler::Context::KeyValuePair::KeyValuePair(quint32 key, quint32
//      value)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::KeyValuePair *ritual_ZN3QV48Compiler7Context12KeyValuePairC1Ejj(
    quint32 key,
    quint32 value) {
  return new QV4::Compiler::Context::KeyValuePair(key, value);
}

//  quint32 QV4::Compiler::Context::KeyValuePair::key() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV48Compiler7Context12KeyValuePair3keyEv(
    const QV4::Compiler::Context::KeyValuePair *self) {
  return self->key();
}

//  quint32 QV4::Compiler::Context::KeyValuePair::value() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK3QV48Compiler7Context12KeyValuePair5valueEv(
    const QV4::Compiler::Context::KeyValuePair *self) {
  return self->value();
}

//  QV4::Compiler::Context::KeyValuePair::~KeyValuePair()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context12KeyValuePairD1Ev(
    QV4::Compiler::Context::KeyValuePair *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::Context::KeyValuePair::KeyValuePair(const
//      QV4::Compiler::Context::KeyValuePair &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::KeyValuePair *ritual_ZN3QV48Compiler7Context12KeyValuePairC1ERKS2_(
    const QV4::Compiler::Context::KeyValuePair *other) {
  return new QV4::Compiler::Context::KeyValuePair(*other);
}

//  reads the data member quint32 QV4::Compiler::Context::KeyValuePair::_key
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV48Compiler7Context12KeyValuePair4_key(
    QV4::Compiler::Context::KeyValuePair *self) {
  return self->_key;
}

//  writes the data member quint32 QV4::Compiler::Context::KeyValuePair::_key
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12KeyValuePair4_key(
    QV4::Compiler::Context::KeyValuePair *self,
    quint32 value) {
  self->_key = value;
}

//  reads the data member quint32
//      QV4::Compiler::Context::KeyValuePair::_value
extern "C" Q_DECL_EXPORT
quint32 ritual_get_3QV48Compiler7Context12KeyValuePair6_value(
    QV4::Compiler::Context::KeyValuePair *self) {
  return self->_value;
}

//  writes the data member quint32
//      QV4::Compiler::Context::KeyValuePair::_value
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Context12KeyValuePair6_value(
    QV4::Compiler::Context::KeyValuePair *self,
    quint32 value) {
  self->_value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Context::KeyValuePair, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Context_KeyValuePair() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Context::KeyValuePair>());
}
