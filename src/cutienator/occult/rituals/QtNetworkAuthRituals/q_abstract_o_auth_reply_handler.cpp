//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/qabstractoauthreplyhandler.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtNetworkAuth/qoauthglobal.h>
#if !defined(QT_NO_HTTP)
#include <QtNetworkAuth/qabstractoauthreplyhandler.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QAbstractOAuthReplyHandler that Python can take functions over in. Every QAbstractOAuthReplyHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_HTTP)
typedef QString * (*CuteQAbstractOAuthReplyHandlerCall0)(const void *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
typedef void (*CuteQAbstractOAuthReplyHandlerCall1)(const void *, QNetworkReply *, int *);
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractOAuthReplyHandlerCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractOAuthReplyHandlerCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthReplyHandlerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthReplyHandlerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthReplyHandlerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthReplyHandlerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractOAuthReplyHandlerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractOAuthReplyHandler : public QAbstractOAuthReplyHandler {
public:
  using QAbstractOAuthReplyHandler::QAbstractOAuthReplyHandler;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZNK26QAbstractOAuthReplyHandler8callbackEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_HTTP)
    if (!std::strcmp(key, "_ZN26QAbstractOAuthReplyHandler20networkReplyFinishedEP13QNetworkReply")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_HTTP)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_HTTP)
  //  QString QAbstractOAuthReplyHandler::callback() const
  QString callback() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall0 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall0>(taken[0]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_HTTP)
  //  void QAbstractOAuthReplyHandler::networkReplyFinished(QNetworkReply
  //      *reply)
  void networkReplyFinished(QNetworkReply *reply) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall1 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall1>(taken[1]);
      call(this, reply, &handled);
      if (handled) return;
    }
  }
#endif  // !defined(QT_NO_HTTP)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall2 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall3 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall4 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall5 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall6 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall7 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQAbstractOAuthReplyHandlerCall8 call = reinterpret_cast<CuteQAbstractOAuthReplyHandlerCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QAbstractOAuthReplyHandler::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QAbstractOAuthReplyHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractOAuthReplyHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QAbstractOAuthReplyHandler10metaObjectEv(
    const QAbstractOAuthReplyHandler *self) {
  return self->metaObject();
}

//  void *QAbstractOAuthReplyHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QAbstractOAuthReplyHandler11qt_metacastEPKc(
    QAbstractOAuthReplyHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractOAuthReplyHandler::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QAbstractOAuthReplyHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractOAuthReplyHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractOAuthReplyHandler::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QAbstractOAuthReplyHandler2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractOAuthReplyHandler::tr(s, c, n));
}

//  QAbstractOAuthReplyHandler::QAbstractOAuthReplyHandler(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractOAuthReplyHandler *ritual_ZN26QAbstractOAuthReplyHandlerC1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractOAuthReplyHandler(parent);
}

//  QAbstractOAuthReplyHandler::~QAbstractOAuthReplyHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractOAuthReplyHandlerD1Ev(
    QAbstractOAuthReplyHandler *self) {
  delete self;
}

//  QString QAbstractOAuthReplyHandler::callback() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QAbstractOAuthReplyHandler8callbackEv(
    const QAbstractOAuthReplyHandler *self) {
  return new QString(self->callback());
}

//  void QAbstractOAuthReplyHandler::networkReplyFinished(QNetworkReply
//      *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractOAuthReplyHandler20networkReplyFinishedEP13QNetworkReply(
    QAbstractOAuthReplyHandler *self,
    QNetworkReply *reply) {
  self->networkReplyFinished(reply);
}

//  void QAbstractOAuthReplyHandler::callbackReceived(const QVariantMap
//      &values)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractOAuthReplyHandler16callbackReceivedERK4QMapI7QString8QVariantE(
    QAbstractOAuthReplyHandler *self,
    const QMap<QString, QVariant> *values) {
  self->callbackReceived(*values);
}

//  void QAbstractOAuthReplyHandler::tokensReceived(const QVariantMap
//      &tokens)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractOAuthReplyHandler14tokensReceivedERK4QMapI7QString8QVariantE(
    QAbstractOAuthReplyHandler *self,
    const QMap<QString, QVariant> *tokens) {
  self->tokensReceived(*tokens);
}

//  void QAbstractOAuthReplyHandler::tokenRequestErrorOccurred(QAbstractOAuth
//      ::Error error, const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractOAuthReplyHandler25tokenRequestErrorOccurredEN14QAbstractOAuth5ErrorERK7QString(
    QAbstractOAuthReplyHandler *self,
    QAbstractOAuth::Error error,
    const QString *errorString) {
  self->tokenRequestErrorOccurred(error, *errorString);
}

//  void QAbstractOAuthReplyHandler::replyDataReceived(const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractOAuthReplyHandler17replyDataReceivedERK10QByteArray(
    QAbstractOAuthReplyHandler *self,
    const QByteArray *data) {
  self->replyDataReceived(*data);
}

//  void QAbstractOAuthReplyHandler::callbackDataReceived(const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAbstractOAuthReplyHandler20callbackDataReceivedERK10QByteArray(
    QAbstractOAuthReplyHandler *self,
    const QByteArray *data) {
  self->callbackDataReceived(*data);
}

//  QAbstractOAuthReplyHandler::QAbstractOAuthReplyHandler(QObjectPrivate &d,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractOAuthReplyHandler *ritual_ZN26QAbstractOAuthReplyHandlerC1ER14QObjectPrivateP7QObject(
    QObjectPrivate *d,
    QObject *parent) {
  return new CuteQAbstractOAuthReplyHandler(*d, parent);
}

//  a Python function taken by a CuteQAbstractOAuthReplyHandler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractOAuthReplyHandler(
    QAbstractOAuthReplyHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractOAuthReplyHandler *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractOAuthReplyHandler, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractOAuthReplyHandler() {
  return &QAbstractOAuthReplyHandler::staticMetaObject;
}

#endif  // !defined(QT_NO_HTTP)
