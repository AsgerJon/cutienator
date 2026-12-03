//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplacereply.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplacereply.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPlaceReply that Python can take functions over in. Every QPlaceReply
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQPlaceReplyCall0)(const void *, int *);
typedef void (*CuteQPlaceReplyCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlaceReplyCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlaceReplyCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceReplyCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceReplyCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceReplyCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceReplyCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceReplyCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlaceReply : public QPlaceReply {
public:
  using QPlaceReply::QPlaceReply;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QPlaceReply4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QPlaceReply5abortEv")) {
      taken[1] = call;
      return true;
    }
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

  //  Type QPlaceReply::type() const
  QPlaceReply::Type type() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQPlaceReplyCall0 call = reinterpret_cast<CuteQPlaceReplyCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QPlaceReply::Type>(given);
    }
    return QPlaceReply::type();
  }

  //  void QPlaceReply::abort()
  void abort() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPlaceReplyCall1 call = reinterpret_cast<CuteQPlaceReplyCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QPlaceReply::abort();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQPlaceReplyCall2 call = reinterpret_cast<CuteQPlaceReplyCall2>(taken[2]);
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
      CuteQPlaceReplyCall3 call = reinterpret_cast<CuteQPlaceReplyCall3>(taken[3]);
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
      CuteQPlaceReplyCall4 call = reinterpret_cast<CuteQPlaceReplyCall4>(taken[4]);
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
      CuteQPlaceReplyCall5 call = reinterpret_cast<CuteQPlaceReplyCall5>(taken[5]);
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
      CuteQPlaceReplyCall6 call = reinterpret_cast<CuteQPlaceReplyCall6>(taken[6]);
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
      CuteQPlaceReplyCall7 call = reinterpret_cast<CuteQPlaceReplyCall7>(taken[7]);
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
      CuteQPlaceReplyCall8 call = reinterpret_cast<CuteQPlaceReplyCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QPlaceReply::metaObject();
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
    return QPlaceReply::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlaceReply::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QPlaceReply10metaObjectEv(
    const QPlaceReply *self) {
  return self->metaObject();
}

//  void *QPlaceReply::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QPlaceReply11qt_metacastEPKc(
    QPlaceReply *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlaceReply::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QPlaceReply11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlaceReply *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlaceReply::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QPlaceReply2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlaceReply::tr(s, c, n));
}

//  QPlaceReply::QPlaceReply(QObject *parent)
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_ZN11QPlaceReplyC1EP7QObject(QObject *parent) {
  return new CuteQPlaceReply(parent);
}

//  QPlaceReply::~QPlaceReply()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReplyD1Ev(QPlaceReply *self) {
  delete self;
}

//  bool QPlaceReply::isFinished() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPlaceReply10isFinishedEv(const QPlaceReply *self) {
  return self->isFinished();
}

//  Type QPlaceReply::type() const
extern "C" Q_DECL_EXPORT
QPlaceReply::Type ritual_ZNK11QPlaceReply4typeEv(const QPlaceReply *self) {
  return self->type();
}

//  QString QPlaceReply::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QPlaceReply11errorStringEv(const QPlaceReply *self) {
  return new QString(self->errorString());
}

//  QPlaceReply::Error QPlaceReply::error() const
extern "C" Q_DECL_EXPORT
QPlaceReply::Error ritual_ZNK11QPlaceReply5errorEv(const QPlaceReply *self) {
  return self->error();
}

//  void QPlaceReply::abort()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReply5abortEv(QPlaceReply *self) {
  self->abort();
}

//  void QPlaceReply::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReply8finishedEv(QPlaceReply *self) {
  self->finished();
}

//  void QPlaceReply::contentUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReply14contentUpdatedEv(QPlaceReply *self) {
  self->contentUpdated();
}

//  void QPlaceReply::aborted()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReply7abortedEv(QPlaceReply *self) {
  self->aborted();
}

//  void QPlaceReply::errorOccurred(QPlaceReply::Error error, const QString
//      &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReply13errorOccurredENS_5ErrorERK7QString(
    QPlaceReply *self,
    QPlaceReply::Error error,
    const QString *errorString) {
  self->errorOccurred(error, *errorString);
}

//  QPlaceReply::QPlaceReply(QPlaceReplyPrivate *a0, QObject *parent)
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_ZN11QPlaceReplyC1EP18QPlaceReplyPrivateP7QObject(
    QPlaceReplyPrivate *a0,
    QObject *parent) {
  return new CuteQPlaceReply(a0, parent);
}

//  void QPlaceReply::setFinished(bool finished)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReply11setFinishedEb(
    QPlaceReply *self,
    bool finished) {
  self->setFinished(finished);
}

//  void QPlaceReply::setError(QPlaceReply::Error error, const QString
//      &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPlaceReply8setErrorENS_5ErrorERK7QString(
    QPlaceReply *self,
    QPlaceReply::Error error,
    const QString *errorString) {
  self->setError(error, *errorString);
}

//  a Python function taken by a CuteQPlaceReply, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlaceReply(
    QPlaceReply *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlaceReply *>(self)->take(key, call);
}

//  the method list moc wrote for QPlaceReply, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlaceReply() {
  return &QPlaceReply::staticMetaObject;
}

//  Type QPlaceReply::type() const
extern "C" Q_DECL_EXPORT
QPlaceReply::Type ritual_own_ZNK11QPlaceReply4typeEv(
    const QPlaceReply *self) {
  return self->QPlaceReply::type();
}

//  void QPlaceReply::abort()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QPlaceReply5abortEv(QPlaceReply *self) {
  self->QPlaceReply::abort();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPlaceReplyPrivate * QPlaceReply::d_ptr
extern "C" Q_DECL_EXPORT
QPlaceReplyPrivate *ritual_get_11QPlaceReply5d_ptr(QPlaceReply *self) {
  return self->d_ptr;
}

//  writes the data member QPlaceReplyPrivate * QPlaceReply::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_11QPlaceReply5d_ptr(
    QPlaceReply *self,
    QPlaceReplyPrivate *value) {
  self->d_ptr = value;
}
