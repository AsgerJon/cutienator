//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qrhivaluemapper_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qrhivaluemapper_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QRhiCallback that Python can take functions over in. Every QRhiCallback
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRhiCallbackCall0)(const void *, QRhi *, int *);
class CuteQRhiCallback : public QRhiCallback {
public:
  using QRhiCallback::QRhiCallback;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiCallback12onRhiCleanupER4QRhi")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QRhiCallback::onRhiCleanup(QRhi &rhi)
  void onRhiCleanup(QRhi &rhi) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRhiCallbackCall0 cuteCall = reinterpret_cast<CuteQRhiCallbackCall0>(taken[0]);
      cuteCall(this, &rhi, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QRhiCallback::~QRhiCallback()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiCallbackD1Ev(QRhiCallback *self) {
  delete self;
}

//  void QRhiCallback::registerCallback(QRhi &rhi)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiCallback16registerCallbackER4QRhi(
    QRhiCallback *self,
    QRhi *rhi) {
  self->registerCallback(*rhi);
}

//  void QRhiCallback::onRhiCleanup(QRhi &rhi)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiCallback12onRhiCleanupER4QRhi(
    QRhiCallback *self,
    QRhi *rhi) {
  self->onRhiCleanup(*rhi);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QRhiCallback::QRhiCallback()
extern "C" Q_DECL_EXPORT
QRhiCallback *ritual_ZN12QRhiCallbackC1Ev() {
  return new CuteQRhiCallback();
}

//  a Python function taken by a CuteQRhiCallback, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiCallback(
    QRhiCallback *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRhiCallback *>(self)->take(key, call);
}

//  the QMetaType of QRhiCallback, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiCallback() {
  return new QMetaType(QMetaType::fromType<QRhiCallback>());
}
