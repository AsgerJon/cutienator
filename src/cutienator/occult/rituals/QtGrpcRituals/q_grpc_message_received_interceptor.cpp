//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcMessageReceivedInterceptor that Python can take functions over in. Every QGrpcMessageReceivedInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGrpcMessageReceivedInterceptorCall0)(const void *, QGrpcInterceptionContext *, QByteArray *, int *);
class CuteQGrpcMessageReceivedInterceptor : public QGrpcMessageReceivedInterceptor {
public:
  using QGrpcMessageReceivedInterceptor::QGrpcMessageReceivedInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN31QGrpcMessageReceivedInterceptor17onMessageReceivedER24QGrpcInterceptionContextR10QByteArray")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QGrpcMessageReceivedInterceptor::onMessageReceived(QGrpcIntercep
  //      tionContext &context, QByteArray &messageData)
  void onMessageReceived(
      QGrpcInterceptionContext &context,
      QByteArray &messageData) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcMessageReceivedInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcMessageReceivedInterceptorCall0>(taken[0]);
      cuteCall(this, &context, &messageData, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGrpcMessageReceivedInterceptor::~QGrpcMessageReceivedInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QGrpcMessageReceivedInterceptorD1Ev(
    QGrpcMessageReceivedInterceptor *self) {
  delete self;
}

//  void QGrpcMessageReceivedInterceptor::onMessageReceived(QGrpcInterception
//      Context &context, QByteArray &messageData)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QGrpcMessageReceivedInterceptor17onMessageReceivedER24QGrpcInterceptionContextR10QByteArray(
    QGrpcMessageReceivedInterceptor *self,
    QGrpcInterceptionContext *context,
    QByteArray *messageData) {
  self->onMessageReceived(*context, *messageData);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcMessageReceivedInterceptor::QGrpcMessageReceivedInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcMessageReceivedInterceptor *ritual_ZN31QGrpcMessageReceivedInterceptorC1Ev() {
  return new CuteQGrpcMessageReceivedInterceptor();
}

//  a Python function taken by a CuteQGrpcMessageReceivedInterceptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcMessageReceivedInterceptor(
    QGrpcMessageReceivedInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcMessageReceivedInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcMessageReceivedInterceptor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcMessageReceivedInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcMessageReceivedInterceptor>());
}
