//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickPathCatmullRomCurve that Python can take functions over in. Every QQuickPathCatmullRomCurve
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(quick_path)
typedef void (*CuteQQuickPathCatmullRomCurveCall0)(const void *, QPainterPath *, const QQuickPathData *, int *);
#endif  // QT_CONFIG(quick_path)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPathCatmullRomCurveCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPathCatmullRomCurveCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPathCatmullRomCurveCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPathCatmullRomCurveCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPathCatmullRomCurveCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPathCatmullRomCurveCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPathCatmullRomCurveCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickPathCatmullRomCurve : public QQuickPathCatmullRomCurve {
public:
  using QQuickPathCatmullRomCurve::QQuickPathCatmullRomCurve;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(quick_path)
    if (!std::strcmp(key, "_ZN11QQuickCurve9addToPathER12QPainterPathRK14QQuickPathData")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_path)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(quick_path)
  //  void QQuickPathCatmullRomCurve::addToPath(QPainterPath &path, const
  //      QQuickPathData &a1)
  void addToPath(QPainterPath &path, const QQuickPathData &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall0 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall0>(taken[0]);
      call(this, &path, &a1, &handled);
      if (handled) return;
    }
    QQuickPathCatmullRomCurve::addToPath(path, a1);
  }
#endif  // QT_CONFIG(quick_path)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall1 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall2 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall3 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall4 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall5 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall6 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickPathCatmullRomCurveCall7 call = reinterpret_cast<CuteQQuickPathCatmullRomCurveCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickPathCatmullRomCurve::metaObject();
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
    return QQuickPathCatmullRomCurve::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickPathCatmullRomCurve::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQuickPathCatmullRomCurve10metaObjectEv(
    const QQuickPathCatmullRomCurve *self) {
  return self->metaObject();
}

//  void *QQuickPathCatmullRomCurve::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQuickPathCatmullRomCurve11qt_metacastEPKc(
    QQuickPathCatmullRomCurve *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPathCatmullRomCurve::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQuickPathCatmullRomCurve11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPathCatmullRomCurve *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPathCatmullRomCurve::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QQuickPathCatmullRomCurve2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPathCatmullRomCurve::tr(s, c, n));
}

//  QQuickPathCatmullRomCurve::QQuickPathCatmullRomCurve(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPathCatmullRomCurve *ritual_ZN25QQuickPathCatmullRomCurveC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickPathCatmullRomCurve(parent);
}

//  void QQuickPathCatmullRomCurve::addToPath(QPainterPath &path, const
//      QQuickPathData &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickPathCatmullRomCurve9addToPathER12QPainterPathRK14QQuickPathData(
    QQuickPathCatmullRomCurve *self,
    QPainterPath *path,
    const QQuickPathData *a1) {
  self->addToPath(*path, *a1);
}

//  a Python function taken by a CuteQQuickPathCatmullRomCurve, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPathCatmullRomCurve(
    QQuickPathCatmullRomCurve *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPathCatmullRomCurve *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickPathCatmullRomCurve, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickPathCatmullRomCurve() {
  return &QQuickPathCatmullRomCurve::staticMetaObject;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  void QQuickPathCatmullRomCurve::addToPath(QPainterPath &path, const
//      QQuickPathData &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QQuickPathCatmullRomCurve9addToPathER12QPainterPathRK14QQuickPathData(
    QQuickPathCatmullRomCurve *self,
    QPainterPath *path,
    const QQuickPathData *a1) {
  self->QQuickPathCatmullRomCurve::addToPath(*path, *a1);
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
