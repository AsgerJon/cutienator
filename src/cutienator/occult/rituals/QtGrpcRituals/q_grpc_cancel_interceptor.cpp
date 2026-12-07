//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcCancelInterceptor that Python can take functions over in. Every QGrpcCancelInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGrpcCancelInterceptorCall0)(const void *, QGrpcInterceptionContext *, int *);
class CuteQGrpcCancelInterceptor : public QGrpcCancelInterceptor {
public:
  using QGrpcCancelInterceptor::QGrpcCancelInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QGrpcCancelInterceptor8onCancelER24QGrpcInterceptionContext")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QGrpcCancelInterceptor::onCancel(QGrpcInterceptionContext
  //      &context)
  void onCancel(QGrpcInterceptionContext &context) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcCancelInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcCancelInterceptorCall0>(taken[0]);
      cuteCall(this, &context, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGrpcCancelInterceptor::~QGrpcCancelInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGrpcCancelInterceptorD1Ev(QGrpcCancelInterceptor *self) {
  delete self;
}

//  void QGrpcCancelInterceptor::onCancel(QGrpcInterceptionContext &context)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGrpcCancelInterceptor8onCancelER24QGrpcInterceptionContext(
    QGrpcCancelInterceptor *self,
    QGrpcInterceptionContext *context) {
  self->onCancel(*context);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcCancelInterceptor::QGrpcCancelInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcCancelInterceptor *ritual_ZN22QGrpcCancelInterceptorC1Ev() {
  return new CuteQGrpcCancelInterceptor();
}

//  a Python function taken by a CuteQGrpcCancelInterceptor, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcCancelInterceptor(
    QGrpcCancelInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcCancelInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcCancelInterceptor, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcCancelInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcCancelInterceptor>());
}
