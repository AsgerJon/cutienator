//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractfileengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractfileengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractFileEngine::ExtensionOption::~ExtensionOption()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractFileEngine15ExtensionOptionD1Ev(
    QAbstractFileEngine::ExtensionOption *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractFileEngine::ExtensionOption::ExtensionOption()
extern "C" Q_DECL_EXPORT
QAbstractFileEngine::ExtensionOption *ritual_ZN19QAbstractFileEngine15ExtensionOptionC1Ev() {
  return new QAbstractFileEngine::ExtensionOption();
}

//  QAbstractFileEngine::ExtensionOption::ExtensionOption(const
//      QAbstractFileEngine::ExtensionOption &other)
extern "C" Q_DECL_EXPORT
QAbstractFileEngine::ExtensionOption *ritual_ZN19QAbstractFileEngine15ExtensionOptionC1ERKS0_(
    const QAbstractFileEngine::ExtensionOption *other) {
  return new QAbstractFileEngine::ExtensionOption(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractFileEngine::ExtensionOption, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractFileEngine_ExtensionOption() {
  return new QMetaType(QMetaType::fromType<QAbstractFileEngine::ExtensionOption>());
}
