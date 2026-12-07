//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qpropertyprivate.h>

//  int QtPrivate::RefCounted::refCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QtPrivate10RefCounted8refCountEv(
    const QtPrivate::RefCounted *self) {
  return self->refCount();
}

//  void QtPrivate::RefCounted::addRef()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate10RefCounted6addRefEv(QtPrivate::RefCounted *self) {
  self->addRef();
}

//  bool QtPrivate::RefCounted::deref()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivate10RefCounted5derefEv(QtPrivate::RefCounted *self) {
  return self->deref();
}

//  QtPrivate::RefCounted::~RefCounted()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate10RefCountedD1Ev(QtPrivate::RefCounted *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::RefCounted::RefCounted()
extern "C" Q_DECL_EXPORT
QtPrivate::RefCounted *ritual_ZN9QtPrivate10RefCountedC1Ev() {
  return new QtPrivate::RefCounted();
}

//  QtPrivate::RefCounted::RefCounted(const QtPrivate::RefCounted &other)
extern "C" Q_DECL_EXPORT
QtPrivate::RefCounted *ritual_ZN9QtPrivate10RefCountedC1ERKS0_(
    const QtPrivate::RefCounted *other) {
  return new QtPrivate::RefCounted(*other);
}

//  reads the data member int QtPrivate::RefCounted::ref
extern "C" Q_DECL_EXPORT
int ritual_get_9QtPrivate10RefCounted3ref(QtPrivate::RefCounted *self) {
  return self->ref;
}

//  writes the data member int QtPrivate::RefCounted::ref
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate10RefCounted3ref(
    QtPrivate::RefCounted *self,
    int value) {
  self->ref = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::RefCounted, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_RefCounted() {
  return new QMetaType(QMetaType::fromType<QtPrivate::RefCounted>());
}
