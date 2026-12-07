//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compilercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::Compiler::Context::PropertyDependencyMap::insert(quint32 key,
//      quint32 value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context21PropertyDependencyMap6insertEjj(
    QV4::Compiler::Context::PropertyDependencyMap *self,
    quint32 key,
    quint32 value) {
  self->insert(key, value);
}

//  QV4::Compiler::Context::PropertyDependencyMap::~PropertyDependencyMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Context21PropertyDependencyMapD1Ev(
    QV4::Compiler::Context::PropertyDependencyMap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::Context::PropertyDependencyMap::PropertyDependencyMap()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::PropertyDependencyMap *ritual_ZN3QV48Compiler7Context21PropertyDependencyMapC1Ev() {
  return new QV4::Compiler::Context::PropertyDependencyMap();
}

//  QV4::Compiler::Context::PropertyDependencyMap::PropertyDependencyMap(cons
//      t QV4::Compiler::Context::PropertyDependencyMap &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Context::PropertyDependencyMap *ritual_ZN3QV48Compiler7Context21PropertyDependencyMapC1ERKS2_(
    const QV4::Compiler::Context::PropertyDependencyMap *other) {
  return new QV4::Compiler::Context::PropertyDependencyMap(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Context::PropertyDependencyMap, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Context_PropertyDependencyMap() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Context::PropertyDependencyMap>());
}
