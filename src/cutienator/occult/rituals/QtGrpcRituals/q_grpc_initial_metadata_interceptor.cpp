//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcInitialMetadataInterceptor that Python can take functions over in. Every QGrpcInitialMetadataInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGrpcInitialMetadataInterceptorCall0)(const void *, QGrpcInterceptionContext *, QMultiHash<QByteArray, QByteArray> *, int *);
class CuteQGrpcInitialMetadataInterceptor : public QGrpcInitialMetadataInterceptor {
public:
  using QGrpcInitialMetadataInterceptor::QGrpcInitialMetadataInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN31QGrpcInitialMetadataInterceptor17onInitialMetadataER24QGrpcInterceptionContextR10QMultiHashI10QByteArrayS3_E")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QGrpcInitialMetadataInterceptor::onInitialMetadata(QGrpcIntercep
  //      tionContext &context, QMultiHash<QByteArray, QByteArray>
  //      &metadata)
  void onInitialMetadata(
      QGrpcInterceptionContext &context,
      QMultiHash<QByteArray, QByteArray> &metadata) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcInitialMetadataInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcInitialMetadataInterceptorCall0>(taken[0]);
      cuteCall(this, &context, &metadata, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGrpcInitialMetadataInterceptor::~QGrpcInitialMetadataInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QGrpcInitialMetadataInterceptorD1Ev(
    QGrpcInitialMetadataInterceptor *self) {
  delete self;
}

//  void QGrpcInitialMetadataInterceptor::onInitialMetadata(QGrpcInterception
//      Context &context, QMultiHash<QByteArray, QByteArray> &metadata)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QGrpcInitialMetadataInterceptor17onInitialMetadataER24QGrpcInterceptionContextR10QMultiHashI10QByteArrayS3_E(
    QGrpcInitialMetadataInterceptor *self,
    QGrpcInterceptionContext *context,
    QMultiHash<QByteArray, QByteArray> *metadata) {
  self->onInitialMetadata(*context, *metadata);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcInitialMetadataInterceptor::QGrpcInitialMetadataInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcInitialMetadataInterceptor *ritual_ZN31QGrpcInitialMetadataInterceptorC1Ev() {
  return new CuteQGrpcInitialMetadataInterceptor();
}

//  a Python function taken by a CuteQGrpcInitialMetadataInterceptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcInitialMetadataInterceptor(
    QGrpcInitialMetadataInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcInitialMetadataInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcInitialMetadataInterceptor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcInitialMetadataInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcInitialMetadataInterceptor>());
}
