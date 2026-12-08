//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DLogic/6.12.0/Qt3DLogic/private/managers_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DLogic/Qt3DLogic>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DLogic/private/managers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DLogic::Logic::HandlerManager::HandlerManager()
extern "C" Q_DECL_EXPORT
Qt3DLogic::Logic::HandlerManager *ritual_ZN9Qt3DLogic5Logic14HandlerManagerC1Ev() {
  return new Qt3DLogic::Logic::HandlerManager();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DLogic::Logic::HandlerManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DLogic_Logic_HandlerManager() {
  return new QMetaType(QMetaType::fromType<Qt3DLogic::Logic::HandlerManager>());
}
