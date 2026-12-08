//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrefcount.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qrefcount.h>

//  bool QtPrivate::RefCount::ref()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivate8RefCount3refEv(QtPrivate::RefCount *self) {
  return self->ref();
}

//  bool QtPrivate::RefCount::deref()
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QtPrivate8RefCount5derefEv(QtPrivate::RefCount *self) {
  return self->deref();
}

//  bool QtPrivate::RefCount::isStatic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate8RefCount8isStaticEv(
    const QtPrivate::RefCount *self) {
  return self->isStatic();
}

//  bool QtPrivate::RefCount::isShared() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QtPrivate8RefCount8isSharedEv(
    const QtPrivate::RefCount *self) {
  return self->isShared();
}

//  void QtPrivate::RefCount::initializeOwned()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate8RefCount15initializeOwnedEv(
    QtPrivate::RefCount *self) {
  self->initializeOwned();
}

//  void QtPrivate::RefCount::initializeUnsharable()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate8RefCount20initializeUnsharableEv(
    QtPrivate::RefCount *self) {
  self->initializeUnsharable();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::RefCount::RefCount()
extern "C" Q_DECL_EXPORT
QtPrivate::RefCount *ritual_ZN9QtPrivate8RefCountC1Ev() {
  return new QtPrivate::RefCount();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::RefCount, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_RefCount() {
  return new QMetaType(QMetaType::fromType<QtPrivate::RefCount>());
}
