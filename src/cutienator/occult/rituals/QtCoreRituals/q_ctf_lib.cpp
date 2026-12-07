//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qctf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(ctf)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qctf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QCtfLib that Python can take functions over in. Every QCtfLib
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQCtfLibCall0)(const void *, const QCtfTracePointEvent *, int *);
typedef void (*CuteQCtfLibCall1)(const void *, const QCtfTracePointEvent *, const QByteArray *, int *);
typedef bool (*CuteQCtfLibCall2)(const void *, int *);
typedef void * (*CuteQCtfLibCall3)(const void *, const QCtfTracePointEvent *, int *);
typedef void (*CuteQCtfLibCall4)(const void *, bool *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCtfLibCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCtfLibCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCtfLibCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCtfLibCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCtfLibCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCtfLibCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCtfLibCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCtfLib : public QCtfLib {
public:
  using QCtfLib::QCtfLib;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QCtfLib17tracepointEnabledERK19QCtfTracePointEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QCtfLib12doTracepointERK19QCtfTracePointEventRK10QByteArray")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QCtfLib14sessionEnabledEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QCtfLib20initializeTracepointERK19QCtfTracePointEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QCtfLib8shutdownEPb")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QCtfLib::tracepointEnabled(const QCtfTracePointEvent &point)
  bool tracepointEnabled(const QCtfTracePointEvent &point) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCtfLibCall0 cuteCall = reinterpret_cast<CuteQCtfLibCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QCtfLib::doTracepoint(const QCtfTracePointEvent &point, const
  //      QByteArray &arr)
  void doTracepoint(
      const QCtfTracePointEvent &point,
      const QByteArray &arr) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCtfLibCall1 cuteCall = reinterpret_cast<CuteQCtfLibCall1>(taken[1]);
      cuteCall(this, &point, &arr, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QCtfLib::sessionEnabled()
  bool sessionEnabled() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCtfLibCall2 cuteCall = reinterpret_cast<CuteQCtfLibCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QCtfTracePointPrivate *QCtfLib::initializeTracepoint(const
  //      QCtfTracePointEvent &point)
  QCtfTracePointPrivate *initializeTracepoint(
      const QCtfTracePointEvent &point) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCtfLibCall3 cuteCall = reinterpret_cast<CuteQCtfLibCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return static_cast<QCtfTracePointPrivate *>(cuteGiven);
    }
    return nullptr;
  }

  //  void QCtfLib::shutdown(bool *shutdown)
  void shutdown(bool *shutdown) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQCtfLibCall4 cuteCall = reinterpret_cast<CuteQCtfLibCall4>(taken[4]);
      cuteCall(this, shutdown, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQCtfLibCall5 cuteCall = reinterpret_cast<CuteQCtfLibCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQCtfLibCall6 cuteCall = reinterpret_cast<CuteQCtfLibCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQCtfLibCall7 cuteCall = reinterpret_cast<CuteQCtfLibCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQCtfLibCall8 cuteCall = reinterpret_cast<CuteQCtfLibCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQCtfLibCall9 cuteCall = reinterpret_cast<CuteQCtfLibCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQCtfLibCall10 cuteCall = reinterpret_cast<CuteQCtfLibCall10>(taken[10]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQCtfLibCall11 cuteCall = reinterpret_cast<CuteQCtfLibCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QCtfLib::metaObject();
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
    return QCtfLib::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCtfLib::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QCtfLib10metaObjectEv(const QCtfLib *self) {
  return self->metaObject();
}

//  void *QCtfLib::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QCtfLib11qt_metacastEPKc(QCtfLib *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCtfLib::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QCtfLib11qt_metacallEN11QMetaObject4CallEiPPv(
    QCtfLib *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCtfLib::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QCtfLib2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QCtfLib::tr(s, c, n));
}

//  QCtfLib::~QCtfLib()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QCtfLibD1Ev(QCtfLib *self) {
  delete self;
}

//  bool QCtfLib::tracepointEnabled(const QCtfTracePointEvent &point)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QCtfLib17tracepointEnabledERK19QCtfTracePointEvent(
    QCtfLib *self,
    const QCtfTracePointEvent *point) {
  return self->tracepointEnabled(*point);
}

//  void QCtfLib::doTracepoint(const QCtfTracePointEvent &point, const
//      QByteArray &arr)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QCtfLib12doTracepointERK19QCtfTracePointEventRK10QByteArray(
    QCtfLib *self,
    const QCtfTracePointEvent *point,
    const QByteArray *arr) {
  self->doTracepoint(*point, *arr);
}

//  bool QCtfLib::sessionEnabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QCtfLib14sessionEnabledEv(QCtfLib *self) {
  return self->sessionEnabled();
}

//  QCtfTracePointPrivate *QCtfLib::initializeTracepoint(const
//      QCtfTracePointEvent &point)
extern "C" Q_DECL_EXPORT
QCtfTracePointPrivate *ritual_ZN7QCtfLib20initializeTracepointERK19QCtfTracePointEvent(
    QCtfLib *self,
    const QCtfTracePointEvent *point) {
  return self->initializeTracepoint(*point);
}

//  void QCtfLib::shutdown(bool *shutdown)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QCtfLib8shutdownEPb(QCtfLib *self, bool *shutdown) {
  self->shutdown(shutdown);
}

//  a Python function taken by a CuteQCtfLib, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCtfLib(QCtfLib *self, const char *key, void *call) {
  return static_cast<CuteQCtfLib *>(self)->take(key, call);
}

//  the method list moc wrote for QCtfLib, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCtfLib() {
  return &QCtfLib::staticMetaObject;
}

#endif  // QT_CONFIG(ctf)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(ctf)

//  QCtfLib::QCtfLib(QObject *parent)
extern "C" Q_DECL_EXPORT
QCtfLib *ritual_ZN7QCtfLibC1EP7QObject(QObject *parent) {
  return new CuteQCtfLib(parent);
}

#endif  // QT_CONFIG(ctf)
