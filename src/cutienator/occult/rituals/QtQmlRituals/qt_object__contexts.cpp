//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlbuiltinfunctions_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlbuiltinfunctions_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QtObject::Contexts::Contexts()
extern "C" Q_DECL_EXPORT
QtObject::Contexts *ritual_ZN8QtObject8ContextsC1Ev() {
  return new QtObject::Contexts();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QtObject::Contexts::~Contexts()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QtObject8ContextsD1Ev(QtObject::Contexts *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtObject::Contexts, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtObject_Contexts() {
  return new QMetaType(QMetaType::fromType<QtObject::Contexts>());
}
