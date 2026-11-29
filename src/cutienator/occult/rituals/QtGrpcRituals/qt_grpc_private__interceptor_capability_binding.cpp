//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>

//  QtGrpcPrivate::InterceptorCapabilityBinding::~InterceptorCapabilityBindin
//      g()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingD1Ev(
    QtGrpcPrivate::InterceptorCapabilityBinding *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtGrpcPrivate::InterceptorCapabilityBinding::InterceptorCapabilityBinding
//      ()
extern "C" Q_DECL_EXPORT
QtGrpcPrivate::InterceptorCapabilityBinding *ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingC1Ev() {
  return new QtGrpcPrivate::InterceptorCapabilityBinding();
}

//  QtGrpcPrivate::InterceptorCapabilityBinding::InterceptorCapabilityBinding
//      (const QtGrpcPrivate::InterceptorCapabilityBinding &other)
extern "C" Q_DECL_EXPORT
QtGrpcPrivate::InterceptorCapabilityBinding *ritual_ZN13QtGrpcPrivate28InterceptorCapabilityBindingC1ERKS0_(
    const QtGrpcPrivate::InterceptorCapabilityBinding *other) {
  return new QtGrpcPrivate::InterceptorCapabilityBinding(*other);
}

//  reads the data member QtGrpc::InterceptorCapability
//      QtGrpcPrivate::InterceptorCapabilityBinding::capability
extern "C" Q_DECL_EXPORT
QtGrpc::InterceptorCapability ritual_get_13QtGrpcPrivate28InterceptorCapabilityBinding10capability(
    QtGrpcPrivate::InterceptorCapabilityBinding *self) {
  return self->capability;
}

//  writes the data member QtGrpc::InterceptorCapability
//      QtGrpcPrivate::InterceptorCapabilityBinding::capability
extern "C" Q_DECL_EXPORT
void ritual_set_13QtGrpcPrivate28InterceptorCapabilityBinding10capability(
    QtGrpcPrivate::InterceptorCapabilityBinding *self,
    QtGrpc::InterceptorCapability value) {
  self->capability = value;
}

//  reads the data member void *
//      QtGrpcPrivate::InterceptorCapabilityBinding::interface
extern "C" Q_DECL_EXPORT
void *ritual_get_13QtGrpcPrivate28InterceptorCapabilityBinding9interface(
    QtGrpcPrivate::InterceptorCapabilityBinding *self) {
  return self->interface;
}

//  writes the data member void *
//      QtGrpcPrivate::InterceptorCapabilityBinding::interface
extern "C" Q_DECL_EXPORT
void ritual_set_13QtGrpcPrivate28InterceptorCapabilityBinding9interface(
    QtGrpcPrivate::InterceptorCapabilityBinding *self,
    void *value) {
  self->interface = value;
}
