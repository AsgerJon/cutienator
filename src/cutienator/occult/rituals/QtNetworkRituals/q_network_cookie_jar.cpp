//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qnetworkcookiejar.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qnetworkcookiejar.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtNetwork/qnetworkcookie.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QNetworkCookieJar may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQNetworkCookieJar : QNetworkCookieJar {
  using QNetworkCookieJar::validateCookie;
};

//  A QNetworkCookieJar that Python can take functions over in. Every QNetworkCookieJar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QNetworkCookie> * (*CuteQNetworkCookieJarCall0)(const void *, const QUrl *, int *);
typedef bool (*CuteQNetworkCookieJarCall1)(const void *, const QList<QNetworkCookie> *, const QUrl *, int *);
typedef bool (*CuteQNetworkCookieJarCall2)(const void *, const QNetworkCookie *, int *);
typedef bool (*CuteQNetworkCookieJarCall3)(const void *, const QNetworkCookie *, int *);
typedef bool (*CuteQNetworkCookieJarCall4)(const void *, const QNetworkCookie *, int *);
typedef bool (*CuteQNetworkCookieJarCall5)(const void *, const QNetworkCookie *, const QUrl *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkCookieJarCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNetworkCookieJarCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkCookieJarCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkCookieJarCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkCookieJarCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkCookieJarCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNetworkCookieJarCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNetworkCookieJar : public QNetworkCookieJar {
public:
  using QNetworkCookieJar::QNetworkCookieJar;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK17QNetworkCookieJar13cookiesForUrlERK4QUrl")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QNetworkCookieJar17setCookiesFromUrlERK5QListI14QNetworkCookieERK4QUrl")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QNetworkCookieJar12insertCookieERK14QNetworkCookie")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QNetworkCookieJar12updateCookieERK14QNetworkCookie")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QNetworkCookieJar12deleteCookieERK14QNetworkCookie")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QNetworkCookieJar14validateCookieERK14QNetworkCookieRK4QUrl")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QList<QNetworkCookie> QNetworkCookieJar::cookiesForUrl(const QUrl
  //      &url) const
  QList<QNetworkCookie> cookiesForUrl(const QUrl &url) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall0 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall0>(taken[0]);
      const QList<QNetworkCookie> * cuteGiven = cuteCall(this, &url, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNetworkCookieJar::cookiesForUrl(url);
  }

  //  bool QNetworkCookieJar::setCookiesFromUrl(const QList<QNetworkCookie>
  //      &cookieList, const QUrl &url)
  bool setCookiesFromUrl(
      const QList<QNetworkCookie> &cookieList,
      const QUrl &url) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall1 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cookieList, &url, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkCookieJar::setCookiesFromUrl(cookieList, url);
  }

  //  bool QNetworkCookieJar::insertCookie(const QNetworkCookie &cookie)
  bool insertCookie(const QNetworkCookie &cookie) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall2 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cookie, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkCookieJar::insertCookie(cookie);
  }

  //  bool QNetworkCookieJar::updateCookie(const QNetworkCookie &cookie)
  bool updateCookie(const QNetworkCookie &cookie) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall3 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cookie, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkCookieJar::updateCookie(cookie);
  }

  //  bool QNetworkCookieJar::deleteCookie(const QNetworkCookie &cookie)
  bool deleteCookie(const QNetworkCookie &cookie) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall4 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cookie, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkCookieJar::deleteCookie(cookie);
  }

  //  bool QNetworkCookieJar::validateCookie(const QNetworkCookie &cookie,
  //      const QUrl &url) const
  bool validateCookie(
      const QNetworkCookie &cookie,
      const QUrl &url) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall5 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cookie, &url, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QNetworkCookieJar::validateCookie(cookie, url);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall6 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall7 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall8 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall9 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall10 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall11 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQNetworkCookieJarCall12 cuteCall = reinterpret_cast<CuteQNetworkCookieJarCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QNetworkCookieJar::metaObject();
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
    return QNetworkCookieJar::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QNetworkCookieJar::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QNetworkCookieJar10metaObjectEv(
    const QNetworkCookieJar *self) {
  return self->metaObject();
}

//  void *QNetworkCookieJar::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QNetworkCookieJar11qt_metacastEPKc(
    QNetworkCookieJar *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNetworkCookieJar::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QNetworkCookieJar11qt_metacallEN11QMetaObject4CallEiPPv(
    QNetworkCookieJar *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNetworkCookieJar::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QNetworkCookieJar2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNetworkCookieJar::tr(s, c, n));
}

//  QNetworkCookieJar::QNetworkCookieJar(QObject *parent)
extern "C" Q_DECL_EXPORT
QNetworkCookieJar *ritual_ZN17QNetworkCookieJarC1EP7QObject(
    QObject *parent) {
  return new CuteQNetworkCookieJar(parent);
}

//  QNetworkCookieJar::~QNetworkCookieJar()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QNetworkCookieJarD1Ev(QNetworkCookieJar *self) {
  delete self;
}

//  QList<QNetworkCookie> QNetworkCookieJar::cookiesForUrl(const QUrl &url)
//      const
extern "C" Q_DECL_EXPORT
QList<QNetworkCookie> *ritual_ZNK17QNetworkCookieJar13cookiesForUrlERK4QUrl(
    const QNetworkCookieJar *self,
    const QUrl *url) {
  return new QList<QNetworkCookie>(self->cookiesForUrl(*url));
}

//  bool QNetworkCookieJar::setCookiesFromUrl(const QList<QNetworkCookie>
//      &cookieList, const QUrl &url)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QNetworkCookieJar17setCookiesFromUrlERK5QListI14QNetworkCookieERK4QUrl(
    QNetworkCookieJar *self,
    const QList<QNetworkCookie> *cookieList,
    const QUrl *url) {
  return self->setCookiesFromUrl(*cookieList, *url);
}

//  bool QNetworkCookieJar::insertCookie(const QNetworkCookie &cookie)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QNetworkCookieJar12insertCookieERK14QNetworkCookie(
    QNetworkCookieJar *self,
    const QNetworkCookie *cookie) {
  return self->insertCookie(*cookie);
}

//  bool QNetworkCookieJar::updateCookie(const QNetworkCookie &cookie)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QNetworkCookieJar12updateCookieERK14QNetworkCookie(
    QNetworkCookieJar *self,
    const QNetworkCookie *cookie) {
  return self->updateCookie(*cookie);
}

//  bool QNetworkCookieJar::deleteCookie(const QNetworkCookie &cookie)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QNetworkCookieJar12deleteCookieERK14QNetworkCookie(
    QNetworkCookieJar *self,
    const QNetworkCookie *cookie) {
  return self->deleteCookie(*cookie);
}

//  QList<QNetworkCookie> QNetworkCookieJar::allCookies() const
extern "C" Q_DECL_EXPORT
QList<QNetworkCookie> *ritual_ZNK17QNetworkCookieJar10allCookiesEv(
    const QNetworkCookieJar *self) {
  return new QList<QNetworkCookie>(self->allCookies());
}

//  void QNetworkCookieJar::setAllCookies(const QList<QNetworkCookie>
//      &cookieList)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QNetworkCookieJar13setAllCookiesERK5QListI14QNetworkCookieE(
    QNetworkCookieJar *self,
    const QList<QNetworkCookie> *cookieList) {
  self->setAllCookies(*cookieList);
}

//  bool QNetworkCookieJar::validateCookie(const QNetworkCookie &cookie,
//      const QUrl &url) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QNetworkCookieJar14validateCookieERK14QNetworkCookieRK4QUrl(
    const QNetworkCookieJar *self,
    const QNetworkCookie *cookie,
    const QUrl *url) {
  return self->validateCookie(*cookie, *url);
}

//  QNetworkCookieJarPrivate *QNetworkCookieJar::d_func()
extern "C" Q_DECL_EXPORT
QNetworkCookieJarPrivate *ritual_ZN17QNetworkCookieJar6d_funcEv(
    QNetworkCookieJar *self) {
  return self->d_func();
}

//  const QNetworkCookieJarPrivate *QNetworkCookieJar::d_func() const
extern "C" Q_DECL_EXPORT
const QNetworkCookieJarPrivate *ritual_ZNK17QNetworkCookieJar6d_funcEv(
    const QNetworkCookieJar *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQNetworkCookieJar, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNetworkCookieJar(
    QNetworkCookieJar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNetworkCookieJar *>(self)->take(key, call);
}

//  the method list moc wrote for QNetworkCookieJar, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNetworkCookieJar() {
  return &QNetworkCookieJar::staticMetaObject;
}

//  bool QNetworkCookieJar::insertCookie(const QNetworkCookie &cookie)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QNetworkCookieJar12insertCookieERK14QNetworkCookie(
    QNetworkCookieJar *self,
    const QNetworkCookie *cookie) {
  return self->QNetworkCookieJar::insertCookie(*cookie);
}

//  bool QNetworkCookieJar::updateCookie(const QNetworkCookie &cookie)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QNetworkCookieJar12updateCookieERK14QNetworkCookie(
    QNetworkCookieJar *self,
    const QNetworkCookie *cookie) {
  return self->QNetworkCookieJar::updateCookie(*cookie);
}

//  bool QNetworkCookieJar::deleteCookie(const QNetworkCookie &cookie)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QNetworkCookieJar12deleteCookieERK14QNetworkCookie(
    QNetworkCookieJar *self,
    const QNetworkCookie *cookie) {
  return self->QNetworkCookieJar::deleteCookie(*cookie);
}

//  bool QNetworkCookieJar::validateCookie(const QNetworkCookie &cookie,
//      const QUrl &url) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QNetworkCookieJar14validateCookieERK14QNetworkCookieRK4QUrl(
    const QNetworkCookieJar *self,
    const QNetworkCookie *cookie,
    const QUrl *url) {
  return static_cast<const OwnQNetworkCookieJar *>(self)->OwnQNetworkCookieJar::validateCookie(
      *cookie,
      *url);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QNetworkCookie> QNetworkCookieJar::cookiesForUrl(const QUrl &url)
//      const
extern "C" Q_DECL_EXPORT
QList<QNetworkCookie> *ritual_own_ZNK17QNetworkCookieJar13cookiesForUrlERK4QUrl(
    const QNetworkCookieJar *self,
    const QUrl *url) {
  return new QList<QNetworkCookie>(
      self->QNetworkCookieJar::cookiesForUrl(
          *url));
}

//  bool QNetworkCookieJar::setCookiesFromUrl(const QList<QNetworkCookie>
//      &cookieList, const QUrl &url)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QNetworkCookieJar17setCookiesFromUrlERK5QListI14QNetworkCookieERK4QUrl(
    QNetworkCookieJar *self,
    const QList<QNetworkCookie> *cookieList,
    const QUrl *url) {
  return self->QNetworkCookieJar::setCookiesFromUrl(*cookieList, *url);
}
