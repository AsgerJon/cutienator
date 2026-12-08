//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractfileengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractfileengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractFileEngine::ExtensionReturn::~ExtensionReturn()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractFileEngine15ExtensionReturnD1Ev(
    QAbstractFileEngine::ExtensionReturn *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractFileEngine::ExtensionReturn::ExtensionReturn()
extern "C" Q_DECL_EXPORT
QAbstractFileEngine::ExtensionReturn *ritual_ZN19QAbstractFileEngine15ExtensionReturnC1Ev() {
  return new QAbstractFileEngine::ExtensionReturn();
}

//  QAbstractFileEngine::ExtensionReturn::ExtensionReturn(const
//      QAbstractFileEngine::ExtensionReturn &other)
extern "C" Q_DECL_EXPORT
QAbstractFileEngine::ExtensionReturn *ritual_ZN19QAbstractFileEngine15ExtensionReturnC1ERKS0_(
    const QAbstractFileEngine::ExtensionReturn *other) {
  return new QAbstractFileEngine::ExtensionReturn(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractFileEngine::ExtensionReturn, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractFileEngine_ExtensionReturn() {
  return new QMetaType(QMetaType::fromType<QAbstractFileEngine::ExtensionReturn>());
}
