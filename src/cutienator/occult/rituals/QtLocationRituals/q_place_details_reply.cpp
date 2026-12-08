//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplacedetailsreply.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplacedetailsreply.h>
#include <QtCore/qstring.h>
#include <QtLocation/qplace.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPlaceDetailsReply that Python can take functions over in. Every QPlaceDetailsReply
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQPlaceDetailsReplyCall0)(const void *, int *);
typedef void (*CuteQPlaceDetailsReplyCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlaceDetailsReplyCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlaceDetailsReplyCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceDetailsReplyCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceDetailsReplyCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceDetailsReplyCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceDetailsReplyCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceDetailsReplyCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlaceDetailsReply : public QPlaceDetailsReply {
public:
  using QPlaceDetailsReply::QPlaceDetailsReply;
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

  //  QPlaceReply::Type QPlaceDetailsReply::type() const
  QPlaceReply::Type type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall0 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceReply::Type>(cuteGiven);
    }
    return QPlaceDetailsReply::type();
  }

  //  void QPlaceReply::abort()
  void abort() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall1 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlaceReply::abort();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall2 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall3 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall4 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall5 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall6 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall7 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlaceDetailsReplyCall8 cuteCall = reinterpret_cast<CuteQPlaceDetailsReplyCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QPlaceDetailsReply::metaObject();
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
    return QPlaceDetailsReply::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlaceDetailsReply::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QPlaceDetailsReply10metaObjectEv(
    const QPlaceDetailsReply *self) {
  return self->metaObject();
}

//  void *QPlaceDetailsReply::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QPlaceDetailsReply11qt_metacastEPKc(
    QPlaceDetailsReply *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlaceDetailsReply::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QPlaceDetailsReply11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlaceDetailsReply *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlaceDetailsReply::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QPlaceDetailsReply2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlaceDetailsReply::tr(s, c, n));
}

//  QPlaceDetailsReply::QPlaceDetailsReply(QObject *parent)
extern "C" Q_DECL_EXPORT
QPlaceDetailsReply *ritual_ZN18QPlaceDetailsReplyC1EP7QObject(
    QObject *parent) {
  return new CuteQPlaceDetailsReply(parent);
}

//  QPlaceDetailsReply::~QPlaceDetailsReply()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPlaceDetailsReplyD1Ev(QPlaceDetailsReply *self) {
  delete self;
}

//  QPlaceReply::Type QPlaceDetailsReply::type() const
extern "C" Q_DECL_EXPORT
QPlaceReply::Type ritual_ZNK18QPlaceDetailsReply4typeEv(
    const QPlaceDetailsReply *self) {
  return self->type();
}

//  QPlace QPlaceDetailsReply::place() const
extern "C" Q_DECL_EXPORT
QPlace *ritual_ZNK18QPlaceDetailsReply5placeEv(
    const QPlaceDetailsReply *self) {
  return new QPlace(self->place());
}

//  void QPlaceDetailsReply::setPlace(const QPlace &place)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QPlaceDetailsReply8setPlaceERK6QPlace(
    QPlaceDetailsReply *self,
    const QPlace *place) {
  self->setPlace(*place);
}

//  a Python function taken by a CuteQPlaceDetailsReply, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlaceDetailsReply(
    QPlaceDetailsReply *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlaceDetailsReply *>(self)->take(key, call);
}

//  the method list moc wrote for QPlaceDetailsReply, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlaceDetailsReply() {
  return &QPlaceDetailsReply::staticMetaObject;
}

//  QPlaceReply::Type QPlaceDetailsReply::type() const
extern "C" Q_DECL_EXPORT
QPlaceReply::Type ritual_own_ZNK18QPlaceDetailsReply4typeEv(
    const QPlaceDetailsReply *self) {
  return self->QPlaceDetailsReply::type();
}
