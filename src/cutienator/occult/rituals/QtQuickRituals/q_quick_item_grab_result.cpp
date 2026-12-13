//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquickitemgrabresult.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitemgrabresult.h>
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickItemGrabResult may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickItemGrabResult : QQuickItemGrabResult {
  using QQuickItemGrabResult::event;
};

//  A QQuickItemGrabResult that Python can take functions over in. Every QQuickItemGrabResult
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickItemGrabResultCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickItemGrabResultCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemGrabResultCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemGrabResultCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemGrabResultCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemGrabResultCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemGrabResultCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickItemGrabResult : public QQuickItemGrabResult {
public:
  using QQuickItemGrabResult::QQuickItemGrabResult;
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
  //  bool QQuickItemGrabResult::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickItemGrabResultCall0 cuteCall = reinterpret_cast<CuteQQuickItemGrabResultCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemGrabResult::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickItemGrabResultCall1 cuteCall = reinterpret_cast<CuteQQuickItemGrabResultCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickItemGrabResultCall2 cuteCall = reinterpret_cast<CuteQQuickItemGrabResultCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickItemGrabResultCall3 cuteCall = reinterpret_cast<CuteQQuickItemGrabResultCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickItemGrabResultCall4 cuteCall = reinterpret_cast<CuteQQuickItemGrabResultCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickItemGrabResultCall5 cuteCall = reinterpret_cast<CuteQQuickItemGrabResultCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickItemGrabResultCall6 cuteCall = reinterpret_cast<CuteQQuickItemGrabResultCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickItemGrabResult::metaObject();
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
    return QQuickItemGrabResult::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickItemGrabResult::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickItemGrabResult10metaObjectEv(
    const QQuickItemGrabResult *self) {
  return self->metaObject();
}

//  void *QQuickItemGrabResult::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickItemGrabResult11qt_metacastEPKc(
    QQuickItemGrabResult *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickItemGrabResult::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickItemGrabResult11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickItemGrabResult *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickItemGrabResult::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuickItemGrabResult2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickItemGrabResult::tr(s, c, n));
}

//  QImage QQuickItemGrabResult::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK20QQuickItemGrabResult5imageEv(
    const QQuickItemGrabResult *self) {
  return new QImage(self->image());
}

//  QUrl QQuickItemGrabResult::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK20QQuickItemGrabResult3urlEv(
    const QQuickItemGrabResult *self) {
  return new QUrl(self->url());
}

//  bool QQuickItemGrabResult::saveToFile(const QString &fileName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickItemGrabResult10saveToFileERK7QString(
    const QQuickItemGrabResult *self,
    const QString *fileName) {
  return self->saveToFile(*fileName);
}

//  bool QQuickItemGrabResult::saveToFile(const QUrl &fileName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQuickItemGrabResult10saveToFileERK4QUrl(
    const QQuickItemGrabResult *self,
    const QUrl *fileName) {
  return self->saveToFile(*fileName);
}

//  bool QQuickItemGrabResult::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QQuickItemGrabResult5eventEP6QEvent(
    QQuickItemGrabResult *self,
    QEvent *a0) {
  return self->event(a0);
}

//  void QQuickItemGrabResult::ready()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickItemGrabResult5readyEv(QQuickItemGrabResult *self) {
  self->ready();
}

//  a Python function taken by a CuteQQuickItemGrabResult, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickItemGrabResult(
    QQuickItemGrabResult *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickItemGrabResult *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickItemGrabResult, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickItemGrabResult() {
  return &QQuickItemGrabResult::staticMetaObject;
}

//  bool QQuickItemGrabResult::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QQuickItemGrabResult5eventEP6QEvent(
    QQuickItemGrabResult *self,
    QEvent *a0) {
  return static_cast<OwnQQuickItemGrabResult *>(self)->OwnQQuickItemGrabResult::event(
      a0);
}
