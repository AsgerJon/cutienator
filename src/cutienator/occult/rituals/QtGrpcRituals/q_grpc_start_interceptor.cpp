//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcStartInterceptor that Python can take functions over in. Every QGrpcStartInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQGrpcStartInterceptorCall0)(const void *, QGrpcInterceptionContext *, QProtobufMessage *, QGrpcCallOptions *, int *);
class CuteQGrpcStartInterceptor : public QGrpcStartInterceptor {
public:
  using QGrpcStartInterceptor::QGrpcStartInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QGrpcStartInterceptor7onStartER24QGrpcInterceptionContextR16QProtobufMessageR16QGrpcCallOptions")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  Continuation QGrpcStartInterceptor::onStart(QGrpcInterceptionContext
  //      &context, QProtobufMessage &message, QGrpcCallOptions
  //      &callOptions)
  QGrpcStartInterceptor::Continuation onStart(
      QGrpcInterceptionContext &context,
      QProtobufMessage &message,
      QGrpcCallOptions &callOptions) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcStartInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcStartInterceptorCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &context, &message, &callOptions, &cuteHandled);
      if (cuteHandled) return static_cast<QGrpcStartInterceptor::Continuation>(cuteGiven);
    }
    return QGrpcStartInterceptor::Continuation();
  }
};

//  QGrpcStartInterceptor::~QGrpcStartInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGrpcStartInterceptorD1Ev(QGrpcStartInterceptor *self) {
  delete self;
}

//  Continuation QGrpcStartInterceptor::onStart(QGrpcInterceptionContext
//      &context, QProtobufMessage &message, QGrpcCallOptions &callOptions)
extern "C" Q_DECL_EXPORT
QGrpcStartInterceptor::Continuation ritual_ZN21QGrpcStartInterceptor7onStartER24QGrpcInterceptionContextR16QProtobufMessageR16QGrpcCallOptions(
    QGrpcStartInterceptor *self,
    QGrpcInterceptionContext *context,
    QProtobufMessage *message,
    QGrpcCallOptions *callOptions) {
  return self->onStart(*context, *message, *callOptions);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcStartInterceptor::QGrpcStartInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcStartInterceptor *ritual_ZN21QGrpcStartInterceptorC1Ev() {
  return new CuteQGrpcStartInterceptor();
}

//  a Python function taken by a CuteQGrpcStartInterceptor, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcStartInterceptor(
    QGrpcStartInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcStartInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcStartInterceptor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcStartInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcStartInterceptor>());
}
