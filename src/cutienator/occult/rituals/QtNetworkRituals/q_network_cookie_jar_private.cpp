//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkcookiejar_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qnetworkcookiejar.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkcookiejar_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QNetworkCookieJarPrivate that Python can take functions over in. Every QNetworkCookieJarPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQNetworkCookieJarPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQNetworkCookieJarPrivate : public QNetworkCookieJarPrivate {
public:
  using QNetworkCookieJarPrivate::QNetworkCookieJarPrivate;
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
      CuteQNetworkCookieJarPrivateCall0 cuteCall = reinterpret_cast<CuteQNetworkCookieJarPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QNetworkCookieJar *QNetworkCookieJarPrivate::q_func()
extern "C" Q_DECL_EXPORT
QNetworkCookieJar *ritual_ZN24QNetworkCookieJarPrivate6q_funcEv(
    QNetworkCookieJarPrivate *self) {
  return self->q_func();
}

//  const QNetworkCookieJar *QNetworkCookieJarPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QNetworkCookieJar *ritual_ZNK24QNetworkCookieJarPrivate6q_funcEv(
    const QNetworkCookieJarPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qnetworkcookie.h>
#include <QtCore/qlist.h>

//  QNetworkCookieJarPrivate::QNetworkCookieJarPrivate()
extern "C" Q_DECL_EXPORT
QNetworkCookieJarPrivate *ritual_ZN24QNetworkCookieJarPrivateC1Ev() {
  return new CuteQNetworkCookieJarPrivate();
}

//  reads the data member QList<QNetworkCookie>
//      QNetworkCookieJarPrivate::allCookies
extern "C" Q_DECL_EXPORT
QList<QNetworkCookie> *ritual_get_24QNetworkCookieJarPrivate10allCookies(
    QNetworkCookieJarPrivate *self) {
  return &self->allCookies;
}

//  writes the data member QList<QNetworkCookie>
//      QNetworkCookieJarPrivate::allCookies
extern "C" Q_DECL_EXPORT
void ritual_set_24QNetworkCookieJarPrivate10allCookies(
    QNetworkCookieJarPrivate *self,
    const QList<QNetworkCookie> *value) {
  self->allCookies = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQNetworkCookieJarPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkCookieJarPrivate(
    QNetworkCookieJarPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkCookieJarPrivate *>(self)->take(key, call);
}

//  the QMetaType of QNetworkCookieJarPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNetworkCookieJarPrivate() {
  return new QMetaType(QMetaType::fromType<QNetworkCookieJarPrivate>());
}
