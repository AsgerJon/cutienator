//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs_impl.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_slot_obj_shared_ptr_get, for SlotObjSharedPtr.get, written
//  by hand on 2026-12-06 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtCore/qobjectdefs.h>

//  QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr()
extern "C" Q_DECL_EXPORT
QtPrivate::SlotObjSharedPtr *ritual_ZN9QtPrivate16SlotObjSharedPtrC1Ev() {
  return new QtPrivate::SlotObjSharedPtr();
}

//  QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(std::nullptr_t a0)
extern "C" Q_DECL_EXPORT
QtPrivate::SlotObjSharedPtr *ritual_ZN9QtPrivate16SlotObjSharedPtrC1EDn() {
  return new QtPrivate::SlotObjSharedPtr(nullptr);
}

//  QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(const SlotObjSharedPtr
//      &other)
extern "C" Q_DECL_EXPORT
QtPrivate::SlotObjSharedPtr *ritual_ZN9QtPrivate16SlotObjSharedPtrC1ERKS0_(
    const QtPrivate::SlotObjSharedPtr *other) {
  return new QtPrivate::SlotObjSharedPtr(*other);
}

//  SlotObjSharedPtr &QtPrivate::SlotObjSharedPtr::operator=(const
//      SlotObjSharedPtr &other)
extern "C" Q_DECL_EXPORT
QtPrivate::SlotObjSharedPtr *ritual_ZN9QtPrivate16SlotObjSharedPtraSERKS0_(
    QtPrivate::SlotObjSharedPtr *self,
    const QtPrivate::SlotObjSharedPtr *other) {
  return &(self->operator=(*other));
}

//  QtPrivate::SlotObjSharedPtr::SlotObjSharedPtr(SlotObjSharedPtr &&other)
extern "C" Q_DECL_EXPORT
QtPrivate::SlotObjSharedPtr *ritual_ZN9QtPrivate16SlotObjSharedPtrC1EOS0_(
    QtPrivate::SlotObjSharedPtr *other) {
  return new QtPrivate::SlotObjSharedPtr(std::move(*other));
}

//  SlotObjSharedPtr &QtPrivate::SlotObjSharedPtr::operator=(SlotObjSharedPtr
//      &&other)
extern "C" Q_DECL_EXPORT
QtPrivate::SlotObjSharedPtr *ritual_ZN9QtPrivate16SlotObjSharedPtraSEOS0_(
    QtPrivate::SlotObjSharedPtr *self,
    QtPrivate::SlotObjSharedPtr *other) {
  return &(self->operator=(std::move(*other)));
}

//  QtPrivate::SlotObjSharedPtr::~SlotObjSharedPtr()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate16SlotObjSharedPtrD1Ev(
    QtPrivate::SlotObjSharedPtr *self) {
  delete self;
}

//  void QtPrivate::SlotObjSharedPtr::swap(SlotObjSharedPtr &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate16SlotObjSharedPtr4swapERS0_(
    QtPrivate::SlotObjSharedPtr *self,
    QtPrivate::SlotObjSharedPtr *other) {
  self->swap(*other);
}

//  bool QtPrivate::SlotObjSharedPtr::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate16SlotObjSharedPtrcvbEv(
    const QtPrivate::SlotObjSharedPtr *self) {
  return self->operator bool();
}

//  Added by hand on 2026-12-06, for SlotObjSharedPtr.get: Qt's 'auto
//  QtPrivate::SlotObjSharedPtr::get() const', whose type C++ works out
//  from its body, 'obj.get()' of the SlotObjUniquePtr inside: a
//  'QtPrivate::QSlotObjectBase *', which the ritual names as it is. The
//  slot object stays the pointer's; nullptr where it holds none.
extern "C" Q_DECL_EXPORT
QtPrivate::QSlotObjectBase *ritual_cute_slot_obj_shared_ptr_get(
    const QtPrivate::SlotObjSharedPtr *self) {
  return self->get();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::SlotObjSharedPtr, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_SlotObjSharedPtr() {
  return new QMetaType(QMetaType::fromType<QtPrivate::SlotObjSharedPtr>());
}
