//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>

//  QtPrivate::FunctorCallBase::~FunctorCallBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate15FunctorCallBaseD1Ev(
    QtPrivate::FunctorCallBase *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::FunctorCallBase::FunctorCallBase()
extern "C" Q_DECL_EXPORT
QtPrivate::FunctorCallBase *ritual_ZN9QtPrivate15FunctorCallBaseC1Ev() {
  return new QtPrivate::FunctorCallBase();
}

//  QtPrivate::FunctorCallBase::FunctorCallBase(const
//      QtPrivate::FunctorCallBase &other)
extern "C" Q_DECL_EXPORT
QtPrivate::FunctorCallBase *ritual_ZN9QtPrivate15FunctorCallBaseC1ERKS0_(
    const QtPrivate::FunctorCallBase *other) {
  return new QtPrivate::FunctorCallBase(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::FunctorCallBase, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_FunctorCallBase() {
  return new QMetaType(QMetaType::fromType<QtPrivate::FunctorCallBase>());
}
