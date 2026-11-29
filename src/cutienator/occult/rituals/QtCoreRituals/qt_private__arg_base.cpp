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
