//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qpropertyprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qpropertyprivate.h>

//  QtPrivate::QPropertyBindingFunction::~QPropertyBindingFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate24QPropertyBindingFunctionD1Ev(
    QtPrivate::QPropertyBindingFunction *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QPropertyBindingFunction::QPropertyBindingFunction()
extern "C" Q_DECL_EXPORT
QtPrivate::QPropertyBindingFunction *ritual_ZN9QtPrivate24QPropertyBindingFunctionC1Ev() {
  return new QtPrivate::QPropertyBindingFunction();
}

//  QtPrivate::QPropertyBindingFunction::QPropertyBindingFunction(const
//      QtPrivate::QPropertyBindingFunction &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QPropertyBindingFunction *ritual_ZN9QtPrivate24QPropertyBindingFunctionC1ERKS0_(
    const QtPrivate::QPropertyBindingFunction *other) {
  return new QtPrivate::QPropertyBindingFunction(*other);
}

//  reads the data member const QtPrivate::BindingFunctionVTable *
//      QtPrivate::QPropertyBindingFunction::vtable
extern "C" Q_DECL_EXPORT
const QtPrivate::BindingFunctionVTable *ritual_get_9QtPrivate24QPropertyBindingFunction6vtable(
    QtPrivate::QPropertyBindingFunction *self) {
  return self->vtable;
}

//  writes the data member const QtPrivate::BindingFunctionVTable *
//      QtPrivate::QPropertyBindingFunction::vtable
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate24QPropertyBindingFunction6vtable(
    QtPrivate::QPropertyBindingFunction *self,
    const QtPrivate::BindingFunctionVTable *value) {
  self->vtable = value;
}

//  reads the data member void * QtPrivate::QPropertyBindingFunction::functor
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate24QPropertyBindingFunction7functor(
    QtPrivate::QPropertyBindingFunction *self) {
  return self->functor;
}

//  writes the data member void *
//      QtPrivate::QPropertyBindingFunction::functor
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate24QPropertyBindingFunction7functor(
    QtPrivate::QPropertyBindingFunction *self,
    void *value) {
  self->functor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QPropertyBindingFunction, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QPropertyBindingFunction() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QPropertyBindingFunction>());
}
