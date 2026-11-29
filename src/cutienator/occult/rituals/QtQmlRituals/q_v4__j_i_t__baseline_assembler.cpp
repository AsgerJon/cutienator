//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4baselineassembler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_jit)
#if QT_CONFIG(qml_jit)
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4baselineassembler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#endif  // QT_CONFIG(qml_jit)
#endif  // QT_CONFIG(qml_jit)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_jit)
#if QT_CONFIG(qml_jit)

//  QV4::JIT::BaselineAssembler::BaselineAssembler(const
//      QV4::JIT::BaselineAssembler &other)
extern "C" Q_DECL_EXPORT
QV4::JIT::BaselineAssembler *ritual_ZN3QV43JIT17BaselineAssemblerC1ERKS1_(
    const QV4::JIT::BaselineAssembler *other) {
  return new QV4::JIT::BaselineAssembler(*other);
}

//  reads the data member void * QV4::JIT::BaselineAssembler::d
extern "C" Q_DECL_EXPORT
void *ritual_get_3QV43JIT17BaselineAssembler1d(
    QV4::JIT::BaselineAssembler *self) {
  return self->d;
}

//  writes the data member void * QV4::JIT::BaselineAssembler::d
extern "C" Q_DECL_EXPORT
void ritual_set_3QV43JIT17BaselineAssembler1d(
    QV4::JIT::BaselineAssembler *self,
    void *value) {
  self->d = value;
}

#endif  // QT_CONFIG(qml_jit)
#endif  // QT_CONFIG(qml_jit)
