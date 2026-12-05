//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qnetworkreplywrappertask.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: 'd_func' gives the private class as
//  QtTaskTree::<Class>Private, as the compiler needs it written.
//  Kept as it is when the generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtTaskTree/qttasktreeglobal.h>
#if QT_CONFIG(network)
#include <QtTaskTree/qnetworkreplywrappertask.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QtTaskTree::QNetworkReplyWrapper may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQtTaskTree_QNetworkReplyWrapper : QtTaskTree::QNetworkReplyWrapper {
  using QtTaskTree::QNetworkReplyWrapper::event;
};

//  A QtTaskTree::QNetworkReplyWrapper that Python can take functions over in. Every QtTaskTree::QNetworkReplyWrapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtTaskTree_QNetworkReplyWrapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtTaskTree_QNetworkReplyWrapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QNetworkReplyWrapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QNetworkReplyWrapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QNetworkReplyWrapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QNetworkReplyWrapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtTaskTree_QNetworkReplyWrapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtTaskTree_QNetworkReplyWrapper : public QtTaskTree::QNetworkReplyWrapper {
public:
  using QtTaskTree::QNetworkReplyWrapper::QNetworkReplyWrapper;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QtTaskTree::QNetworkReplyWrapper::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQtTaskTree_QNetworkReplyWrapperCall0 call = reinterpret_cast<CuteQtTaskTree_QNetworkReplyWrapperCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QtTaskTree::QNetworkReplyWrapper::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQtTaskTree_QNetworkReplyWrapperCall1 call = reinterpret_cast<CuteQtTaskTree_QNetworkReplyWrapperCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQtTaskTree_QNetworkReplyWrapperCall2 call = reinterpret_cast<CuteQtTaskTree_QNetworkReplyWrapperCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQtTaskTree_QNetworkReplyWrapperCall3 call = reinterpret_cast<CuteQtTaskTree_QNetworkReplyWrapperCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQtTaskTree_QNetworkReplyWrapperCall4 call = reinterpret_cast<CuteQtTaskTree_QNetworkReplyWrapperCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQtTaskTree_QNetworkReplyWrapperCall5 call = reinterpret_cast<CuteQtTaskTree_QNetworkReplyWrapperCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQtTaskTree_QNetworkReplyWrapperCall6 call = reinterpret_cast<CuteQtTaskTree_QNetworkReplyWrapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QtTaskTree::QNetworkReplyWrapper::metaObject();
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
    return QtTaskTree::QNetworkReplyWrapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtTaskTree::QNetworkReplyWrapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QtTaskTree20QNetworkReplyWrapper10metaObjectEv(
    const QtTaskTree::QNetworkReplyWrapper *self) {
  return self->metaObject();
}

//  void *QtTaskTree::QNetworkReplyWrapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QtTaskTree20QNetworkReplyWrapper11qt_metacastEPKc(
    QtTaskTree::QNetworkReplyWrapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QtTaskTree::QNetworkReplyWrapper::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QtTaskTree20QNetworkReplyWrapper2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtTaskTree::QNetworkReplyWrapper::tr(s, c, n));
}

//  QNetworkReplyWrapperPrivate *QtTaskTree::QNetworkReplyWrapper::d_func()
extern "C" Q_DECL_EXPORT
QtTaskTree::QNetworkReplyWrapperPrivate *ritual_ZN10QtTaskTree20QNetworkReplyWrapper6d_funcEv(
    QtTaskTree::QNetworkReplyWrapper *self) {
  return self->d_func();
}

//  const QNetworkReplyWrapperPrivate
//      *QtTaskTree::QNetworkReplyWrapper::d_func() const
extern "C" Q_DECL_EXPORT
const QtTaskTree::QNetworkReplyWrapperPrivate *ritual_ZNK10QtTaskTree20QNetworkReplyWrapper6d_funcEv(
    const QtTaskTree::QNetworkReplyWrapper *self) {
  return self->d_func();
}

//  QtTaskTree::QNetworkReplyWrapper::QNetworkReplyWrapper()
extern "C" Q_DECL_EXPORT
QtTaskTree::QNetworkReplyWrapper *ritual_ZN10QtTaskTree20QNetworkReplyWrapperC1Ev() {
  return new CuteQtTaskTree_QNetworkReplyWrapper();
}

//  a Python function taken by a CuteQtTaskTree_QNetworkReplyWrapper, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtTaskTree_QNetworkReplyWrapper(
    QtTaskTree::QNetworkReplyWrapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtTaskTree_QNetworkReplyWrapper *>(self)->take(key, call);
}

//  the method list moc wrote for QtTaskTree::QNetworkReplyWrapper, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtTaskTree_QNetworkReplyWrapper() {
  return &QtTaskTree::QNetworkReplyWrapper::staticMetaObject;
}

//  bool QtTaskTree::QNetworkReplyWrapper::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QtTaskTree20QNetworkReplyWrapper5eventEP6QEvent(
    QtTaskTree::QNetworkReplyWrapper *self,
    QEvent *event) {
  return static_cast<OwnQtTaskTree_QNetworkReplyWrapper *>(self)->OwnQtTaskTree_QNetworkReplyWrapper::event(
      event);
}

#endif  // QT_CONFIG(network)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(network)
#include <QtNetwork/qnetworkrequest.h>
#include <QtCore/qbytearray.h>
#include <QtNetwork/qsslerror.h>
#include <QtCore/qlist.h>

//  QtTaskTree::QNetworkReplyWrapper::QNetworkReplyWrapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QtTaskTree::QNetworkReplyWrapper *ritual_ZN10QtTaskTree20QNetworkReplyWrapperC1EP7QObject(
    QObject *parent) {
  return new CuteQtTaskTree_QNetworkReplyWrapper(parent);
}

//  void QtTaskTree::QNetworkReplyWrapper::setRequest(const QNetworkRequest
//      &request)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper10setRequestERK15QNetworkRequest(
    QtTaskTree::QNetworkReplyWrapper *self,
    const QNetworkRequest *request) {
  self->setRequest(*request);
}

//  void QtTaskTree::QNetworkReplyWrapper::setOperation(QNetworkAccessManager
//      ::Operation operation)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper12setOperationEN21QNetworkAccessManager9OperationE(
    QtTaskTree::QNetworkReplyWrapper *self,
    QNetworkAccessManager::Operation operation) {
  self->setOperation(operation);
}

//  void QtTaskTree::QNetworkReplyWrapper::setVerb(const QByteArray &verb)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper7setVerbERK10QByteArray(
    QtTaskTree::QNetworkReplyWrapper *self,
    const QByteArray *verb) {
  self->setVerb(*verb);
}

//  void QtTaskTree::QNetworkReplyWrapper::setData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper7setDataERK10QByteArray(
    QtTaskTree::QNetworkReplyWrapper *self,
    const QByteArray *data) {
  self->setData(*data);
}

//  void QtTaskTree::QNetworkReplyWrapper::setNetworkAccessManager(QNetworkAc
//      cessManager *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper23setNetworkAccessManagerEP21QNetworkAccessManager(
    QtTaskTree::QNetworkReplyWrapper *self,
    QNetworkAccessManager *manager) {
  self->setNetworkAccessManager(manager);
}

//  QNetworkReply *QtTaskTree::QNetworkReplyWrapper::reply() const
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_ZNK10QtTaskTree20QNetworkReplyWrapper5replyEv(
    const QtTaskTree::QNetworkReplyWrapper *self) {
  return self->reply();
}

//  void QtTaskTree::QNetworkReplyWrapper::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper5startEv(
    QtTaskTree::QNetworkReplyWrapper *self) {
  self->start();
}

//  void QtTaskTree::QNetworkReplyWrapper::started()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper7startedEv(
    QtTaskTree::QNetworkReplyWrapper *self) {
  self->started();
}

//  void QtTaskTree::QNetworkReplyWrapper::downloadProgress(qint64
//      bytesReceived, qint64 bytesTotal)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper16downloadProgressExx(
    QtTaskTree::QNetworkReplyWrapper *self,
    qint64 bytesReceived,
    qint64 bytesTotal) {
  self->downloadProgress(bytesReceived, bytesTotal);
}

#if QT_CONFIG(ssl)
//  void QtTaskTree::QNetworkReplyWrapper::sslErrors(const QList<QSslError>
//      &errors)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper9sslErrorsERK5QListI9QSslErrorE(
    QtTaskTree::QNetworkReplyWrapper *self,
    const QList<QSslError> *errors) {
  self->sslErrors(*errors);
}
#endif  // QT_CONFIG(ssl)

//  void QtTaskTree::QNetworkReplyWrapper::done(QtTaskTree::DoneResult
//      result)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapper4doneENS_10DoneResultE(
    QtTaskTree::QNetworkReplyWrapper *self,
    QtTaskTree::DoneResult result) {
  self->done(result);
}

//  bool QtTaskTree::QNetworkReplyWrapper::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QtTaskTree20QNetworkReplyWrapper5eventEP6QEvent(
    QtTaskTree::QNetworkReplyWrapper *self,
    QEvent *event) {
  return self->event(event);
}

#endif  // QT_CONFIG(network)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(network)

//  int QtTaskTree::QNetworkReplyWrapper::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QtTaskTree20QNetworkReplyWrapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QtTaskTree::QNetworkReplyWrapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QtTaskTree::QNetworkReplyWrapper::~QNetworkReplyWrapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QNetworkReplyWrapperD1Ev(
    QtTaskTree::QNetworkReplyWrapper *self) {
  delete self;
}

#endif  // QT_CONFIG(network)
