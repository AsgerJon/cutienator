//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcFinishedInterceptor that Python can take functions over in. Every QGrpcFinishedInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGrpcFinishedInterceptorCall0)(const void *, QGrpcInterceptionContext *, QGrpcStatus *, int *);
class CuteQGrpcFinishedInterceptor : public QGrpcFinishedInterceptor {
public:
  using QGrpcFinishedInterceptor::QGrpcFinishedInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QGrpcFinishedInterceptor10onFinishedER24QGrpcInterceptionContextR11QGrpcStatus")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QGrpcFinishedInterceptor::onFinished(QGrpcInterceptionContext
  //      &context, QGrpcStatus &status)
  void onFinished(
      QGrpcInterceptionContext &context,
      QGrpcStatus &status) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcFinishedInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcFinishedInterceptorCall0>(taken[0]);
      cuteCall(this, &context, &status, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGrpcFinishedInterceptor::~QGrpcFinishedInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGrpcFinishedInterceptorD1Ev(
    QGrpcFinishedInterceptor *self) {
  delete self;
}

//  void QGrpcFinishedInterceptor::onFinished(QGrpcInterceptionContext
//      &context, QGrpcStatus &status)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGrpcFinishedInterceptor10onFinishedER24QGrpcInterceptionContextR11QGrpcStatus(
    QGrpcFinishedInterceptor *self,
    QGrpcInterceptionContext *context,
    QGrpcStatus *status) {
  self->onFinished(*context, *status);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcFinishedInterceptor::QGrpcFinishedInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcFinishedInterceptor *ritual_ZN24QGrpcFinishedInterceptorC1Ev() {
  return new CuteQGrpcFinishedInterceptor();
}

//  a Python function taken by a CuteQGrpcFinishedInterceptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcFinishedInterceptor(
    QGrpcFinishedInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcFinishedInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcFinishedInterceptor, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcFinishedInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcFinishedInterceptor>());
}
