//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qabstractactioninput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qabstractactioninput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DInput::QAbstractActionInputPrivate::QAbstractActionInputPrivate()
extern "C" Q_DECL_EXPORT
Qt3DInput::QAbstractActionInputPrivate *ritual_ZN9Qt3DInput27QAbstractActionInputPrivateC1Ev() {
  return new Qt3DInput::QAbstractActionInputPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QAbstractActionInputPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QAbstractActionInputPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QAbstractActionInputPrivate>());
}
