//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qwindowcapture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qwindowcapture_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QWindowCapturePrivate that Python can take functions over in. Every QWindowCapturePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWindowCapturePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWindowCapturePrivate : public QWindowCapturePrivate {
public:
  using QWindowCapturePrivate::QWindowCapturePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWindowCapturePrivateCall0 cuteCall = reinterpret_cast<CuteQWindowCapturePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWindowCapturePrivate *QWindowCapturePrivate::get(QWindowCapture
//      &capture)
extern "C" Q_DECL_EXPORT
QWindowCapturePrivate *ritual_ZN21QWindowCapturePrivate3getER14QWindowCapture(
    QWindowCapture *capture) {
  return QWindowCapturePrivate::get(*capture);
}

//  void QWindowCapturePrivate::setIgnoreCursor(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWindowCapturePrivate15setIgnoreCursorEb(
    QWindowCapturePrivate *self,
    bool a0) {
  self->setIgnoreCursor(a0);
}

//  void QWindowCapturePrivate::setIgnoreDropShadow(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWindowCapturePrivate19setIgnoreDropShadowEb(
    QWindowCapturePrivate *self,
    bool a0) {
  self->setIgnoreDropShadow(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QMediaCaptureSession *
//      QWindowCapturePrivate::captureSession
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_get_21QWindowCapturePrivate14captureSession(
    QWindowCapturePrivate *self) {
  return self->captureSession;
}

//  writes the data member QMediaCaptureSession *
//      QWindowCapturePrivate::captureSession
extern "C" Q_DECL_EXPORT
void ritual_set_21QWindowCapturePrivate14captureSession(
    QWindowCapturePrivate *self,
    QMediaCaptureSession *value) {
  self->captureSession = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQWindowCapturePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowCapturePrivate(
    QWindowCapturePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowCapturePrivate *>(self)->take(key, call);
}
