//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatforminputcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatforminputcontext_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QPlatformInputContextPrivate that Python can take functions over in. Every QPlatformInputContextPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQPlatformInputContextPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQPlatformInputContextPrivate : public QPlatformInputContextPrivate {
public:
  using QPlatformInputContextPrivate::QPlatformInputContextPrivate;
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
      CuteQPlatformInputContextPrivateCall0 cuteCall = reinterpret_cast<CuteQPlatformInputContextPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QPlatformInputContextPrivate::QPlatformInputContextPrivate()
extern "C" Q_DECL_EXPORT
QPlatformInputContextPrivate *ritual_ZN28QPlatformInputContextPrivateC1Ev() {
  return new CuteQPlatformInputContextPrivate();
}

//  QPlatformInputContextPrivate::~QPlatformInputContextPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformInputContextPrivateD1Ev(
    QPlatformInputContextPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQPlatformInputContextPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformInputContextPrivate(
    QPlatformInputContextPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformInputContextPrivate *>(self)->take(key, call);
}

//  the QMetaType of QPlatformInputContextPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformInputContextPrivate() {
  return new QMetaType(QMetaType::fromType<QPlatformInputContextPrivate>());
}
