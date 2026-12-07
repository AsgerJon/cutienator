//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcWritesDoneInterceptor that Python can take functions over in. Every QGrpcWritesDoneInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGrpcWritesDoneInterceptorCall0)(const void *, QGrpcInterceptionContext *, int *);
class CuteQGrpcWritesDoneInterceptor : public QGrpcWritesDoneInterceptor {
public:
  using QGrpcWritesDoneInterceptor::QGrpcWritesDoneInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QGrpcWritesDoneInterceptor12onWritesDoneER24QGrpcInterceptionContext")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void
  //      QGrpcWritesDoneInterceptor::onWritesDone(QGrpcInterceptionContext
  //      &context)
  void onWritesDone(QGrpcInterceptionContext &context) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcWritesDoneInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcWritesDoneInterceptorCall0>(taken[0]);
      cuteCall(this, &context, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGrpcWritesDoneInterceptor::~QGrpcWritesDoneInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGrpcWritesDoneInterceptorD1Ev(
    QGrpcWritesDoneInterceptor *self) {
  delete self;
}

//  void QGrpcWritesDoneInterceptor::onWritesDone(QGrpcInterceptionContext
//      &context)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGrpcWritesDoneInterceptor12onWritesDoneER24QGrpcInterceptionContext(
    QGrpcWritesDoneInterceptor *self,
    QGrpcInterceptionContext *context) {
  self->onWritesDone(*context);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcWritesDoneInterceptor::QGrpcWritesDoneInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcWritesDoneInterceptor *ritual_ZN26QGrpcWritesDoneInterceptorC1Ev() {
  return new CuteQGrpcWritesDoneInterceptor();
}

//  a Python function taken by a CuteQGrpcWritesDoneInterceptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcWritesDoneInterceptor(
    QGrpcWritesDoneInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcWritesDoneInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcWritesDoneInterceptor, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcWritesDoneInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcWritesDoneInterceptor>());
}
