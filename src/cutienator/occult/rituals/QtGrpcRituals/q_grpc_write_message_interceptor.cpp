//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcWriteMessageInterceptor that Python can take functions over in. Every QGrpcWriteMessageInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGrpcWriteMessageInterceptorCall0)(const void *, QGrpcInterceptionContext *, QProtobufMessage *, int *);
class CuteQGrpcWriteMessageInterceptor : public QGrpcWriteMessageInterceptor {
public:
  using QGrpcWriteMessageInterceptor::QGrpcWriteMessageInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN28QGrpcWriteMessageInterceptor14onWriteMessageER24QGrpcInterceptionContextR16QProtobufMessage")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void
  //      QGrpcWriteMessageInterceptor::onWriteMessage(QGrpcInterceptionCon
  //      text &context, QProtobufMessage &message)
  void onWriteMessage(
      QGrpcInterceptionContext &context,
      QProtobufMessage &message) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcWriteMessageInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcWriteMessageInterceptorCall0>(taken[0]);
      cuteCall(this, &context, &message, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGrpcWriteMessageInterceptor::~QGrpcWriteMessageInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QGrpcWriteMessageInterceptorD1Ev(
    QGrpcWriteMessageInterceptor *self) {
  delete self;
}

//  void
//      QGrpcWriteMessageInterceptor::onWriteMessage(QGrpcInterceptionContext
//      &context, QProtobufMessage &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QGrpcWriteMessageInterceptor14onWriteMessageER24QGrpcInterceptionContextR16QProtobufMessage(
    QGrpcWriteMessageInterceptor *self,
    QGrpcInterceptionContext *context,
    QProtobufMessage *message) {
  self->onWriteMessage(*context, *message);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcWriteMessageInterceptor::QGrpcWriteMessageInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcWriteMessageInterceptor *ritual_ZN28QGrpcWriteMessageInterceptorC1Ev() {
  return new CuteQGrpcWriteMessageInterceptor();
}

//  a Python function taken by a CuteQGrpcWriteMessageInterceptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcWriteMessageInterceptor(
    QGrpcWriteMessageInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcWriteMessageInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcWriteMessageInterceptor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcWriteMessageInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcWriteMessageInterceptor>());
}
