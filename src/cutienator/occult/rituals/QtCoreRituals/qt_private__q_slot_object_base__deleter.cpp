//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qobjectdefs.h>

//  void QtPrivate::QSlotObjectBase::Deleter::operator()(QSlotObjectBase *p)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9QtPrivate15QSlotObjectBase7DeleterclEPS0_(
    const QtPrivate::QSlotObjectBase::Deleter *self,
    QtPrivate::QSlotObjectBase *p) {
  self->operator()(p);
}

//  void QtPrivate::QSlotObjectBase::Deleter::cleanup(QSlotObjectBase *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate15QSlotObjectBase7Deleter7cleanupEPS0_(
    QtPrivate::QSlotObjectBase *p) {
  QtPrivate::QSlotObjectBase::Deleter::cleanup(p);
}

//  QtPrivate::QSlotObjectBase::Deleter::~Deleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate15QSlotObjectBase7DeleterD1Ev(
    QtPrivate::QSlotObjectBase::Deleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QSlotObjectBase::Deleter::Deleter()
extern "C" Q_DECL_EXPORT
QtPrivate::QSlotObjectBase::Deleter *ritual_ZN9QtPrivate15QSlotObjectBase7DeleterC1Ev() {
  return new QtPrivate::QSlotObjectBase::Deleter();
}

//  QtPrivate::QSlotObjectBase::Deleter::Deleter(const
//      QtPrivate::QSlotObjectBase::Deleter &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QSlotObjectBase::Deleter *ritual_ZN9QtPrivate15QSlotObjectBase7DeleterC1ERKS1_(
    const QtPrivate::QSlotObjectBase::Deleter *other) {
  return new QtPrivate::QSlotObjectBase::Deleter(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QSlotObjectBase::Deleter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QSlotObjectBase_Deleter() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QSlotObjectBase::Deleter>());
}
