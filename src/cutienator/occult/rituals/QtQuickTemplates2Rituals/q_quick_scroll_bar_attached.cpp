//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickscrollbar_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickscrollbar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickScrollBarAttached that Python can take functions over in. Every QQuickScrollBarAttached
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickScrollBarAttachedCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickScrollBarAttachedCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickScrollBarAttachedCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickScrollBarAttachedCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickScrollBarAttachedCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickScrollBarAttachedCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickScrollBarAttachedCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickScrollBarAttached : public QQuickScrollBarAttached {
public:
  using QQuickScrollBarAttached::QQuickScrollBarAttached;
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
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickScrollBarAttachedCall0 call = reinterpret_cast<CuteQQuickScrollBarAttachedCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickScrollBarAttachedCall1 call = reinterpret_cast<CuteQQuickScrollBarAttachedCall1>(taken[1]);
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
      CuteQQuickScrollBarAttachedCall2 call = reinterpret_cast<CuteQQuickScrollBarAttachedCall2>(taken[2]);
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
      CuteQQuickScrollBarAttachedCall3 call = reinterpret_cast<CuteQQuickScrollBarAttachedCall3>(taken[3]);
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
      CuteQQuickScrollBarAttachedCall4 call = reinterpret_cast<CuteQQuickScrollBarAttachedCall4>(taken[4]);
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
      CuteQQuickScrollBarAttachedCall5 call = reinterpret_cast<CuteQQuickScrollBarAttachedCall5>(taken[5]);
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
      CuteQQuickScrollBarAttachedCall6 call = reinterpret_cast<CuteQQuickScrollBarAttachedCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickScrollBarAttached::metaObject();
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
    return QQuickScrollBarAttached::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickScrollBarAttached::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickScrollBarAttached10metaObjectEv(
    const QQuickScrollBarAttached *self) {
  return self->metaObject();
}

//  void *QQuickScrollBarAttached::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickScrollBarAttached11qt_metacastEPKc(
    QQuickScrollBarAttached *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickScrollBarAttached::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickScrollBarAttached11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickScrollBarAttached *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickScrollBarAttached::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickScrollBarAttached2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickScrollBarAttached::tr(s, c, n));
}

//  QQuickScrollBarAttached::QQuickScrollBarAttached(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickScrollBarAttached *ritual_ZN23QQuickScrollBarAttachedC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickScrollBarAttached(parent);
}

//  QQuickScrollBarAttached::~QQuickScrollBarAttached()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickScrollBarAttachedD1Ev(QQuickScrollBarAttached *self) {
  delete self;
}

//  QQuickScrollBar *QQuickScrollBarAttached::horizontal() const
extern "C" Q_DECL_EXPORT
QQuickScrollBar *ritual_ZNK23QQuickScrollBarAttached10horizontalEv(
    const QQuickScrollBarAttached *self) {
  return self->horizontal();
}

//  void QQuickScrollBarAttached::setHorizontal(QQuickScrollBar *horizontal)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickScrollBarAttached13setHorizontalEP15QQuickScrollBar(
    QQuickScrollBarAttached *self,
    QQuickScrollBar *horizontal) {
  self->setHorizontal(horizontal);
}

//  QQuickScrollBar *QQuickScrollBarAttached::vertical() const
extern "C" Q_DECL_EXPORT
QQuickScrollBar *ritual_ZNK23QQuickScrollBarAttached8verticalEv(
    const QQuickScrollBarAttached *self) {
  return self->vertical();
}

//  void QQuickScrollBarAttached::setVertical(QQuickScrollBar *vertical)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickScrollBarAttached11setVerticalEP15QQuickScrollBar(
    QQuickScrollBarAttached *self,
    QQuickScrollBar *vertical) {
  self->setVertical(vertical);
}

//  void QQuickScrollBarAttached::horizontalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickScrollBarAttached17horizontalChangedEv(
    QQuickScrollBarAttached *self) {
  self->horizontalChanged();
}

//  void QQuickScrollBarAttached::verticalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickScrollBarAttached15verticalChangedEv(
    QQuickScrollBarAttached *self) {
  self->verticalChanged();
}

//  QQuickScrollBarAttachedPrivate *QQuickScrollBarAttached::d_func()
extern "C" Q_DECL_EXPORT
QQuickScrollBarAttachedPrivate *ritual_ZN23QQuickScrollBarAttached6d_funcEv(
    QQuickScrollBarAttached *self) {
  return self->d_func();
}

//  const QQuickScrollBarAttachedPrivate *QQuickScrollBarAttached::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickScrollBarAttachedPrivate *ritual_ZNK23QQuickScrollBarAttached6d_funcEv(
    const QQuickScrollBarAttached *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQQuickScrollBarAttached, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickScrollBarAttached(
    QQuickScrollBarAttached *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickScrollBarAttached *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickScrollBarAttached, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickScrollBarAttached() {
  return &QQuickScrollBarAttached::staticMetaObject;
}
