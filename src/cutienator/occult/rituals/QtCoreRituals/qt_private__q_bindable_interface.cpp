//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qproperty.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qproperty.h>

//  QtPrivate::QBindableInterface::~QBindableInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate18QBindableInterfaceD1Ev(
    QtPrivate::QBindableInterface *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QBindableInterface::QBindableInterface()
extern "C" Q_DECL_EXPORT
QtPrivate::QBindableInterface *ritual_ZN9QtPrivate18QBindableInterfaceC1Ev() {
  return new QtPrivate::QBindableInterface();
}

//  QtPrivate::QBindableInterface::QBindableInterface(const
//      QtPrivate::QBindableInterface &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QBindableInterface *ritual_ZN9QtPrivate18QBindableInterfaceC1ERKS0_(
    const QtPrivate::QBindableInterface *other) {
  return new QtPrivate::QBindableInterface(*other);
}

//  reads the data member Getter QtPrivate::QBindableInterface::getter
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QBindableInterface6getter(
    QtPrivate::QBindableInterface *self) {
  return reinterpret_cast<void *>(self->getter);
}

//  writes the data member Getter QtPrivate::QBindableInterface::getter
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QBindableInterface6getter(
    QtPrivate::QBindableInterface *self,
    void *value) {
  self->getter = reinterpret_cast<QtPrivate::QBindableInterface::Getter>(value);
}

//  reads the data member Setter QtPrivate::QBindableInterface::setter
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QBindableInterface6setter(
    QtPrivate::QBindableInterface *self) {
  return reinterpret_cast<void *>(self->setter);
}

//  writes the data member Setter QtPrivate::QBindableInterface::setter
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QBindableInterface6setter(
    QtPrivate::QBindableInterface *self,
    void *value) {
  self->setter = reinterpret_cast<QtPrivate::QBindableInterface::Setter>(value);
}

//  reads the data member BindingGetter
//      QtPrivate::QBindableInterface::getBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QBindableInterface10getBinding(
    QtPrivate::QBindableInterface *self) {
  return reinterpret_cast<void *>(self->getBinding);
}

//  writes the data member BindingGetter
//      QtPrivate::QBindableInterface::getBinding
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QBindableInterface10getBinding(
    QtPrivate::QBindableInterface *self,
    void *value) {
  self->getBinding = reinterpret_cast<QtPrivate::QBindableInterface::BindingGetter>(value);
}

//  reads the data member BindingSetter
//      QtPrivate::QBindableInterface::setBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QBindableInterface10setBinding(
    QtPrivate::QBindableInterface *self) {
  return reinterpret_cast<void *>(self->setBinding);
}

//  writes the data member BindingSetter
//      QtPrivate::QBindableInterface::setBinding
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QBindableInterface10setBinding(
    QtPrivate::QBindableInterface *self,
    void *value) {
  self->setBinding = reinterpret_cast<QtPrivate::QBindableInterface::BindingSetter>(value);
}

//  reads the data member MakeBinding
//      QtPrivate::QBindableInterface::makeBinding
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QBindableInterface11makeBinding(
    QtPrivate::QBindableInterface *self) {
  return reinterpret_cast<void *>(self->makeBinding);
}

//  writes the data member MakeBinding
//      QtPrivate::QBindableInterface::makeBinding
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QBindableInterface11makeBinding(
    QtPrivate::QBindableInterface *self,
    void *value) {
  self->makeBinding = reinterpret_cast<QtPrivate::QBindableInterface::MakeBinding>(value);
}

//  reads the data member SetObserver
//      QtPrivate::QBindableInterface::setObserver
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QBindableInterface11setObserver(
    QtPrivate::QBindableInterface *self) {
  return reinterpret_cast<void *>(self->setObserver);
}

//  writes the data member SetObserver
//      QtPrivate::QBindableInterface::setObserver
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QBindableInterface11setObserver(
    QtPrivate::QBindableInterface *self,
    void *value) {
  self->setObserver = reinterpret_cast<QtPrivate::QBindableInterface::SetObserver>(value);
}

//  reads the data member GetMetaType QtPrivate::QBindableInterface::metaType
extern "C" Q_DECL_EXPORT
void *ritual_get_9QtPrivate18QBindableInterface8metaType(
    QtPrivate::QBindableInterface *self) {
  return reinterpret_cast<void *>(self->metaType);
}

//  writes the data member GetMetaType
//      QtPrivate::QBindableInterface::metaType
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate18QBindableInterface8metaType(
    QtPrivate::QBindableInterface *self,
    void *value) {
  self->metaType = reinterpret_cast<QtPrivate::QBindableInterface::GetMetaType>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QBindableInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QBindableInterface() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QBindableInterface>());
}
