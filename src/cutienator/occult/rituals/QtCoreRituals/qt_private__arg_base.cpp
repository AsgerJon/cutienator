//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstring.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstring.h>

//  QtPrivate::ArgBase::~ArgBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate7ArgBaseD1Ev(QtPrivate::ArgBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::ArgBase::ArgBase()
extern "C" Q_DECL_EXPORT
QtPrivate::ArgBase *ritual_ZN9QtPrivate7ArgBaseC1Ev() {
  return new QtPrivate::ArgBase();
}

//  QtPrivate::ArgBase::ArgBase(const QtPrivate::ArgBase &other)
extern "C" Q_DECL_EXPORT
QtPrivate::ArgBase *ritual_ZN9QtPrivate7ArgBaseC1ERKS0_(
    const QtPrivate::ArgBase *other) {
  return new QtPrivate::ArgBase(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::ArgBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_ArgBase() {
  return new QMetaType(QMetaType::fromType<QtPrivate::ArgBase>());
}
