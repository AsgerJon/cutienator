//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractfileengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractfileengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractFileEngine::UnMapExtensionOption::UnMapExtensionOption(uchar *p)
extern "C" Q_DECL_EXPORT
QAbstractFileEngine::UnMapExtensionOption *ritual_ZN19QAbstractFileEngine20UnMapExtensionOptionC1EPh(
    uchar *p) {
  return new QAbstractFileEngine::UnMapExtensionOption(p);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractFileEngine::UnMapExtensionOption, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractFileEngine_UnMapExtensionOption() {
  return new QMetaType(QMetaType::fromType<QAbstractFileEngine::UnMapExtensionOption>());
}
