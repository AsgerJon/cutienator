//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qhwvideobuffer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qhwvideobuffer_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QVideoFrameTexturesHandles that Python can take functions over in. Every QVideoFrameTexturesHandles
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef quint64 (*CuteQVideoFrameTexturesHandlesCall0)(const void *, QRhi *, int, int *);
class CuteQVideoFrameTexturesHandles : public QVideoFrameTexturesHandles {
public:
  using QVideoFrameTexturesHandles::QVideoFrameTexturesHandles;
  CuteQVideoFrameTexturesHandles(const QVideoFrameTexturesHandles & other) : QVideoFrameTexturesHandles(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QVideoFrameTexturesHandles13textureHandleER4QRhii")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  quint64 QVideoFrameTexturesHandles::textureHandle(QRhi &a0, int a1)
  quint64 textureHandle(QRhi &a0, int a1) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQVideoFrameTexturesHandlesCall0 cuteCall = reinterpret_cast<CuteQVideoFrameTexturesHandlesCall0>(taken[0]);
      quint64 cuteGiven = cuteCall(this, &a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVideoFrameTexturesHandles::textureHandle(a0, a1);
  }
};

//  QVideoFrameTexturesHandles::~QVideoFrameTexturesHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QVideoFrameTexturesHandlesD1Ev(
    QVideoFrameTexturesHandles *self) {
  delete self;
}

//  quint64 QVideoFrameTexturesHandles::textureHandle(QRhi &a0, int a1)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN26QVideoFrameTexturesHandles13textureHandleER4QRhii(
    QVideoFrameTexturesHandles *self,
    QRhi *a0,
    int a1) {
  return self->textureHandle(*a0, a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVideoFrameTexturesHandles::QVideoFrameTexturesHandles()
extern "C" Q_DECL_EXPORT
QVideoFrameTexturesHandles *ritual_ZN26QVideoFrameTexturesHandlesC1Ev() {
  return new CuteQVideoFrameTexturesHandles();
}

//  QVideoFrameTexturesHandles::QVideoFrameTexturesHandles(const
//      QVideoFrameTexturesHandles &other)
extern "C" Q_DECL_EXPORT
QVideoFrameTexturesHandles *ritual_ZN26QVideoFrameTexturesHandlesC1ERKS_(
    const QVideoFrameTexturesHandles *other) {
  return new CuteQVideoFrameTexturesHandles(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  quint64 QVideoFrameTexturesHandles::textureHandle(QRhi &a0, int a1)
extern "C" Q_DECL_EXPORT
quint64 ritual_own_ZN26QVideoFrameTexturesHandles13textureHandleER4QRhii(
    QVideoFrameTexturesHandles *self,
    QRhi *a0,
    int a1) {
  return self->QVideoFrameTexturesHandles::textureHandle(*a0, a1);
}

//  a Python function taken by a CuteQVideoFrameTexturesHandles, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVideoFrameTexturesHandles(
    QVideoFrameTexturesHandles *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVideoFrameTexturesHandles *>(self)->take(key, call);
}

//  the QMetaType of QVideoFrameTexturesHandles, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoFrameTexturesHandles() {
  return new QMetaType(QMetaType::fromType<QVideoFrameTexturesHandles>());
}
