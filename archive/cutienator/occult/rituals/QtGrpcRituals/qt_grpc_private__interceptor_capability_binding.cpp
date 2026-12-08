//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: the Cute++ class CuteQGrpcInterceptor with
//  ritual_cute_interceptor_make, ritual_cute_interceptor_drop and
//  ritual_cute_interceptor_binding, for
//  QtGrpcPrivate.InterceptorCapabilityBinding.extractFrom.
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

//  Added by hand on 2026-12-06, for
//  QtGrpcPrivate.InterceptorCapabilityBinding.extractFrom and through it
//  QGrpcInterceptorChain.add and QGrpcInterceptorChain.set: the C++ object
//  standing for an interceptor of Python.
//
//  Qt's template 'InterceptorCapabilityBinding::extractFrom<T>(T
//  *interceptor)' gives, for each of Qt's eight interceptor classes that T
//  is built on, the address of that part of the object, and Qt's chain
//  calls the one function of the class through it. A class of Python built
//  on one or several of the cute interceptor classes has no C++ object
//  with such parts: a cute object stands in front of one C++ object of one
//  class of Qt. So this Cute++ class is built on all eight, and each of the
//  eight functions calls the one function of C that Python gave, with the
//  address of the object, the place of its class among Qt's eight
//  ('QtGrpcPrivate::InterceptorTypes', which is also the bit of its
//  capability), and the address of each thing Qt handed it. Python finds
//  its interceptor by the address and calls the function of that name on
//  it. What the function of C gives is read for 'onStart' alone, as its
//  Continuation.
typedef int (*CuteInterceptorCall)(
    void *self, int place, void *first, void *second, void *third);

class CuteQGrpcInterceptor final
    : public QGrpcStartInterceptor,
      public QGrpcInitialMetadataInterceptor,
      public QGrpcMessageReceivedInterceptor,
      public QGrpcWriteMessageInterceptor,
      public QGrpcWritesDoneInterceptor,
      public QGrpcTrailingMetadataInterceptor,
      public QGrpcFinishedInterceptor,
      public QGrpcCancelInterceptor {
public:
  explicit CuteQGrpcInterceptor(CuteInterceptorCall call)
      : cuteCall(call) {}

  CuteInterceptorCall cuteCall;

  Continuation onStart(
      QGrpcInterceptionContext &context,
      QProtobufMessage &message,
      QGrpcCallOptions &callOptions) override {
    return static_cast<Continuation>(
        cuteCall(this, 0, &context, &message, &callOptions));
  }

  void onInitialMetadata(
      QGrpcInterceptionContext &context,
      QMultiHash<QByteArray, QByteArray> &metadata) override {
    cuteCall(this, 1, &context, &metadata, nullptr);
  }

  void onMessageReceived(
      QGrpcInterceptionContext &context,
      QByteArray &messageData) override {
    cuteCall(this, 2, &context, &messageData, nullptr);
  }

  void onWriteMessage(
      QGrpcInterceptionContext &context,
      QProtobufMessage &message) override {
    cuteCall(this, 3, &context, &message, nullptr);
  }

  void onWritesDone(QGrpcInterceptionContext &context) override {
    cuteCall(this, 4, &context, nullptr, nullptr);
  }

  void onTrailingMetadata(
      QGrpcInterceptionContext &context,
      QMultiHash<QByteArray, QByteArray> &metadata) override {
    cuteCall(this, 5, &context, &metadata, nullptr);
  }

  void onFinished(
      QGrpcInterceptionContext &context,
      QGrpcStatus &status) override {
    cuteCall(this, 6, &context, &status, nullptr);
  }

  void onCancel(QGrpcInterceptionContext &context) override {
    cuteCall(this, 7, &context, nullptr, nullptr);
  }
};

//  Makes the C++ object standing for one interceptor of Python, which
//  calls the function of C given. Python keeps the address beside its
//  interceptor, and removes the object when that one goes.
extern "C" Q_DECL_EXPORT
void *ritual_cute_interceptor_make(void *call) {
  return new CuteQGrpcInterceptor(
      reinterpret_cast<CuteInterceptorCall>(call));
}

//  Removes a C++ object 'ritual_cute_interceptor_make' made.
extern "C" Q_DECL_EXPORT
void ritual_cute_interceptor_drop(void *interceptor) {
  delete static_cast<CuteQGrpcInterceptor *>(interceptor);
}

//  Gives a copy, for Python to own, of one of the bindings that Qt's
//  template 'InterceptorCapabilityBinding::extractFrom<T>' gives for the
//  Cute++ class: that of the class at 'place' among Qt's eight, with its
//  capability and the address of that part of the object. Python asks for
//  those of the classes its interceptor is built on. No address for a
//  place Qt has no class at.
extern "C" Q_DECL_EXPORT
QtGrpcPrivate::InterceptorCapabilityBinding *ritual_cute_interceptor_binding(
    void *interceptor,
    int place) {
  const auto bindings =
      QtGrpcPrivate::InterceptorCapabilityBinding::extractFrom(
          static_cast<CuteQGrpcInterceptor *>(interceptor));
  if (place < 0 || static_cast<size_t>(place) >= bindings.size())
    return nullptr;
  return new QtGrpcPrivate::InterceptorCapabilityBinding(
      bindings[static_cast<size_t>(place)]);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtGrpcPrivate::InterceptorCapabilityBinding, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtGrpcPrivate_InterceptorCapabilityBinding() {
  return new QMetaType(QMetaType::fromType<QtGrpcPrivate::InterceptorCapabilityBinding>());
}
