//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannel/6.12.0/QtWebChannel/private/qwebchannel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtWebChannel/qwebchannel.h>
#include <QtWebChannel/QtWebChannel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebChannel/private/qwebchannel_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QWebChannelPrivate that Python can take functions over in. Every QWebChannelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWebChannelPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWebChannelPrivate : public QWebChannelPrivate {
public:
  using QWebChannelPrivate::QWebChannelPrivate;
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
      CuteQWebChannelPrivateCall0 cuteCall = reinterpret_cast<CuteQWebChannelPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWebChannel *QWebChannelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWebChannel *ritual_ZN18QWebChannelPrivate6q_funcEv(
    QWebChannelPrivate *self) {
  return self->q_func();
}

//  const QWebChannel *QWebChannelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWebChannel *ritual_ZNK18QWebChannelPrivate6q_funcEv(
    const QWebChannelPrivate *self) {
  return self->q_func();
}

//  void QWebChannelPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWebChannelPrivate4initEv(QWebChannelPrivate *self) {
  self->init();
}

//  void QWebChannelPrivate::_q_transportDestroyed(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWebChannelPrivate21_q_transportDestroyedEP7QObject(
    QWebChannelPrivate *self,
    QObject *object) {
  self->_q_transportDestroyed(object);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtWebChannel/qwebchannelabstracttransport.h>
#include <QtCore/qlist.h>

//  QWebChannelPrivate::QWebChannelPrivate()
extern "C" Q_DECL_EXPORT
QWebChannelPrivate *ritual_ZN18QWebChannelPrivateC1Ev() {
  return new CuteQWebChannelPrivate();
}

//  reads the data member QList<QWebChannelAbstractTransport *>
//      QWebChannelPrivate::transports
extern "C" Q_DECL_EXPORT
QList<QWebChannelAbstractTransport *> *ritual_get_18QWebChannelPrivate10transports(
    QWebChannelPrivate *self) {
  return &self->transports;
}

//  writes the data member QList<QWebChannelAbstractTransport *>
//      QWebChannelPrivate::transports
extern "C" Q_DECL_EXPORT
void ritual_set_18QWebChannelPrivate10transports(
    QWebChannelPrivate *self,
    const QList<QWebChannelAbstractTransport *> *value) {
  self->transports = *value;
}

//  reads the data member QMetaObjectPublisher *
//      QWebChannelPrivate::publisher
extern "C" Q_DECL_EXPORT
QMetaObjectPublisher *ritual_get_18QWebChannelPrivate9publisher(
    QWebChannelPrivate *self) {
  return self->publisher;
}

//  writes the data member QMetaObjectPublisher *
//      QWebChannelPrivate::publisher
extern "C" Q_DECL_EXPORT
void ritual_set_18QWebChannelPrivate9publisher(
    QWebChannelPrivate *self,
    QMetaObjectPublisher *value) {
  self->publisher = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQWebChannelPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWebChannelPrivate(
    QWebChannelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWebChannelPrivate *>(self)->take(key, call);
}

//  the QMetaType of QWebChannelPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebChannelPrivate() {
  return new QMetaType(QMetaType::fromType<QWebChannelPrivate>());
}
