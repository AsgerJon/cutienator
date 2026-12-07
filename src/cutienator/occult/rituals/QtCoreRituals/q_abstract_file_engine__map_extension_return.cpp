//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractfileengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractfileengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractFileEngine::MapExtensionReturn::MapExtensionReturn()
extern "C" Q_DECL_EXPORT
QAbstractFileEngine::MapExtensionReturn *ritual_ZN19QAbstractFileEngine18MapExtensionReturnC1Ev() {
  return new QAbstractFileEngine::MapExtensionReturn();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractFileEngine::MapExtensionReturn, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractFileEngine_MapExtensionReturn() {
  return new QMetaType(QMetaType::fromType<QAbstractFileEngine::MapExtensionReturn>());
}
