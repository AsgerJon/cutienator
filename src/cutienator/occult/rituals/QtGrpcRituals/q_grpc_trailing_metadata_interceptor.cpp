//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpc/qgrpcinterceptor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGrpc/qgrpcinterceptor.h>
#include <cstring>

//  A QGrpcTrailingMetadataInterceptor that Python can take functions over in. Every QGrpcTrailingMetadataInterceptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGrpcTrailingMetadataInterceptorCall0)(const void *, QGrpcInterceptionContext *, QMultiHash<QByteArray, QByteArray> *, int *);
class CuteQGrpcTrailingMetadataInterceptor : public QGrpcTrailingMetadataInterceptor {
public:
  using QGrpcTrailingMetadataInterceptor::QGrpcTrailingMetadataInterceptor;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN32QGrpcTrailingMetadataInterceptor18onTrailingMetadataER24QGrpcInterceptionContextR10QMultiHashI10QByteArrayS3_E")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QGrpcTrailingMetadataInterceptor::onTrailingMetadata(QGrpcInterc
  //      eptionContext &context, QMultiHash<QByteArray, QByteArray>
  //      &metadata)
  void onTrailingMetadata(
      QGrpcInterceptionContext &context,
      QMultiHash<QByteArray, QByteArray> &metadata) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGrpcTrailingMetadataInterceptorCall0 cuteCall = reinterpret_cast<CuteQGrpcTrailingMetadataInterceptorCall0>(taken[0]);
      cuteCall(this, &context, &metadata, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QGrpcTrailingMetadataInterceptor::~QGrpcTrailingMetadataInterceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGrpcTrailingMetadataInterceptorD1Ev(
    QGrpcTrailingMetadataInterceptor *self) {
  delete self;
}

//  void QGrpcTrailingMetadataInterceptor::onTrailingMetadata(QGrpcIntercepti
//      onContext &context, QMultiHash<QByteArray, QByteArray> &metadata)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QGrpcTrailingMetadataInterceptor18onTrailingMetadataER24QGrpcInterceptionContextR10QMultiHashI10QByteArrayS3_E(
    QGrpcTrailingMetadataInterceptor *self,
    QGrpcInterceptionContext *context,
    QMultiHash<QByteArray, QByteArray> *metadata) {
  self->onTrailingMetadata(*context, *metadata);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QGrpcTrailingMetadataInterceptor::QGrpcTrailingMetadataInterceptor()
extern "C" Q_DECL_EXPORT
QGrpcTrailingMetadataInterceptor *ritual_ZN32QGrpcTrailingMetadataInterceptorC1Ev() {
  return new CuteQGrpcTrailingMetadataInterceptor();
}

//  a Python function taken by a CuteQGrpcTrailingMetadataInterceptor, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGrpcTrailingMetadataInterceptor(
    QGrpcTrailingMetadataInterceptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGrpcTrailingMetadataInterceptor *>(self)->take(key, call);
}

//  the QMetaType of QGrpcTrailingMetadataInterceptor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGrpcTrailingMetadataInterceptor() {
  return new QMetaType(QMetaType::fromType<QGrpcTrailingMetadataInterceptor>());
}
