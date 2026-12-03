//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dlightmapbaker_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: added by hand: 'ritual_callback_ZN21QQuick3
//  DLightmapBaker4bakeESt8functionIFvRK4QMapI7QString8QVariantEPNS_13BakingC
//  ontrolEEE', 'ritual_callback_ZN21QQuick3DLightmapBaker7denoiseESt8functio
//  nIFvRK4QMapI7QString8QVariantEPNS_13BakingControlEEE'. Kept as it is when
//  the generator runs again.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dlightmapbaker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DLightmapBaker that Python can take functions over in. Every QQuick3DLightmapBaker
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DLightmapBakerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DLightmapBakerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DLightmapBakerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DLightmapBakerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DLightmapBakerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DLightmapBakerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DLightmapBakerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DLightmapBaker : public QQuick3DLightmapBaker {
public:
  using QQuick3DLightmapBaker::QQuick3DLightmapBaker;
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
      CuteQQuick3DLightmapBakerCall0 call = reinterpret_cast<CuteQQuick3DLightmapBakerCall0>(taken[0]);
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
      CuteQQuick3DLightmapBakerCall1 call = reinterpret_cast<CuteQQuick3DLightmapBakerCall1>(taken[1]);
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
      CuteQQuick3DLightmapBakerCall2 call = reinterpret_cast<CuteQQuick3DLightmapBakerCall2>(taken[2]);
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
      CuteQQuick3DLightmapBakerCall3 call = reinterpret_cast<CuteQQuick3DLightmapBakerCall3>(taken[3]);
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
      CuteQQuick3DLightmapBakerCall4 call = reinterpret_cast<CuteQQuick3DLightmapBakerCall4>(taken[4]);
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
      CuteQQuick3DLightmapBakerCall5 call = reinterpret_cast<CuteQQuick3DLightmapBakerCall5>(taken[5]);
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
      CuteQQuick3DLightmapBakerCall6 call = reinterpret_cast<CuteQQuick3DLightmapBakerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DLightmapBaker::metaObject();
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
    return QQuick3DLightmapBaker::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DLightmapBaker::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QQuick3DLightmapBaker10metaObjectEv(
    const QQuick3DLightmapBaker *self) {
  return self->metaObject();
}

//  void *QQuick3DLightmapBaker::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQuick3DLightmapBaker11qt_metacastEPKc(
    QQuick3DLightmapBaker *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DLightmapBaker::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuick3DLightmapBaker11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DLightmapBaker *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DLightmapBaker::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QQuick3DLightmapBaker2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DLightmapBaker::tr(s, c, n));
}

//  QQuick3DLightmapBaker::QQuick3DLightmapBaker(QQuick3DViewport *view)
extern "C" Q_DECL_EXPORT
QQuick3DLightmapBaker *ritual_ZN21QQuick3DLightmapBakerC1EP16QQuick3DViewport(
    QQuick3DViewport *view) {
  return new CuteQQuick3DLightmapBaker(view);
}

//  QQuick3DLightmapBaker::~QQuick3DLightmapBaker()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBakerD1Ev(QQuick3DLightmapBaker *self) {
  delete self;
}

//  void QQuick3DLightmapBaker::bake(Callback callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBaker4bakeESt8functionIFvRK4QMapI7QString8QVariantEPNS_13BakingControlEEE(
    QQuick3DLightmapBaker *self,
    const QQuick3DLightmapBaker::Callback *callback) {
  self->bake(*callback);
}

//  void QQuick3DLightmapBaker::bake()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBaker4bakeEv(QQuick3DLightmapBaker *self) {
  self->bake();
}

//  void QQuick3DLightmapBaker::denoise(Callback callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBaker7denoiseESt8functionIFvRK4QMapI7QString8QVariantEPNS_13BakingControlEEE(
    QQuick3DLightmapBaker *self,
    const QQuick3DLightmapBaker::Callback *callback) {
  self->denoise(*callback);
}

//  void QQuick3DLightmapBaker::denoise()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBaker7denoiseEv(
    QQuick3DLightmapBaker *self) {
  self->denoise();
}

//  void QQuick3DLightmapBaker::onLmCancelButtonClicked()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBaker23onLmCancelButtonClickedEv(
    QQuick3DLightmapBaker *self) {
  self->onLmCancelButtonClicked();
}

//  void QQuick3DLightmapBaker::onLmWindowClosing(QQuickCloseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBaker17onLmWindowClosingEP16QQuickCloseEvent(
    QQuick3DLightmapBaker *self,
    QQuickCloseEvent *event) {
  self->onLmWindowClosing(event);
}

//  void QQuick3DLightmapBaker::updateView()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DLightmapBaker10updateViewEv(
    QQuick3DLightmapBaker *self) {
  self->updateView();
}

//  a Python function taken by a CuteQQuick3DLightmapBaker, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DLightmapBaker(
    QQuick3DLightmapBaker *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DLightmapBaker *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DLightmapBaker, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DLightmapBaker() {
  return &QQuick3DLightmapBaker::staticMetaObject;
}

//  void QQuick3DLightmapBaker::bake(Callback callback)
extern "C" Q_DECL_EXPORT
void ritual_callback_ZN21QQuick3DLightmapBaker4bakeESt8functionIFvRK4QMapI7QString8QVariantEPNS_13BakingControlEEE(
    QQuick3DLightmapBaker *self,
    void *call,
    void *context) {
  auto function = reinterpret_cast<void (*)(
      void *, const QVariantMap *, QQuick3DLightmapBaker::BakingControl *)>(
          call);
  auto callback = [function, context](
      const QVariantMap &map,
      QQuick3DLightmapBaker::BakingControl *control) {
    function(context, &map, control);
  };
  self->bake(callback);
}

//  void QQuick3DLightmapBaker::denoise(Callback callback)
extern "C" Q_DECL_EXPORT
void ritual_callback_ZN21QQuick3DLightmapBaker7denoiseESt8functionIFvRK4QMapI7QString8QVariantEPNS_13BakingControlEEE(
    QQuick3DLightmapBaker *self,
    void *call,
    void *context) {
  auto function = reinterpret_cast<void (*)(
      void *, const QVariantMap *, QQuick3DLightmapBaker::BakingControl *)>(
          call);
  auto callback = [function, context](
      const QVariantMap &map,
      QQuick3DLightmapBaker::BakingControl *control) {
    function(context, &map, control);
  };
  self->denoise(callback);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQuick3DLightmapBaker::m_bakingRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DLightmapBaker17m_bakingRequested(
    QQuick3DLightmapBaker *self) {
  return self->m_bakingRequested;
}

//  writes the data member bool QQuick3DLightmapBaker::m_bakingRequested
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DLightmapBaker17m_bakingRequested(
    QQuick3DLightmapBaker *self,
    bool value) {
  self->m_bakingRequested = value;
}

//  reads the data member bool QQuick3DLightmapBaker::m_denoisingRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DLightmapBaker20m_denoisingRequested(
    QQuick3DLightmapBaker *self) {
  return self->m_denoisingRequested;
}

//  writes the data member bool QQuick3DLightmapBaker::m_denoisingRequested
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DLightmapBaker20m_denoisingRequested(
    QQuick3DLightmapBaker *self,
    bool value) {
  self->m_denoisingRequested = value;
}

//  reads the data member bool QQuick3DLightmapBaker::m_currentlyBaking
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DLightmapBaker17m_currentlyBaking(
    QQuick3DLightmapBaker *self) {
  return self->m_currentlyBaking;
}

//  writes the data member bool QQuick3DLightmapBaker::m_currentlyBaking
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DLightmapBaker17m_currentlyBaking(
    QQuick3DLightmapBaker *self,
    bool value) {
  self->m_currentlyBaking = value;
}

//  reads the data member BakingControl *
//      QQuick3DLightmapBaker::m_bakingControl
extern "C" Q_DECL_EXPORT
QQuick3DLightmapBaker::BakingControl *ritual_get_21QQuick3DLightmapBaker15m_bakingControl(
    QQuick3DLightmapBaker *self) {
  return self->m_bakingControl;
}

//  writes the data member BakingControl *
//      QQuick3DLightmapBaker::m_bakingControl
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DLightmapBaker15m_bakingControl(
    QQuick3DLightmapBaker *self,
    QQuick3DLightmapBaker::BakingControl *value) {
  self->m_bakingControl = value;
}

//  reads the data member QQuick3DViewport * QQuick3DLightmapBaker::m_view
extern "C" Q_DECL_EXPORT
QQuick3DViewport *ritual_get_21QQuick3DLightmapBaker6m_view(
    QQuick3DLightmapBaker *self) {
  return self->m_view;
}

//  writes the data member QQuick3DViewport * QQuick3DLightmapBaker::m_view
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DLightmapBaker6m_view(
    QQuick3DLightmapBaker *self,
    QQuick3DViewport *value) {
  self->m_view = value;
}

//  reads the data member QQuickView * QQuick3DLightmapBaker::m_lmWindow
extern "C" Q_DECL_EXPORT
QQuickView *ritual_get_21QQuick3DLightmapBaker10m_lmWindow(
    QQuick3DLightmapBaker *self) {
  return self->m_lmWindow;
}

//  writes the data member QQuickView * QQuick3DLightmapBaker::m_lmWindow
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DLightmapBaker10m_lmWindow(
    QQuick3DLightmapBaker *self,
    QQuickView *value) {
  self->m_lmWindow = value;
}

//  reads the data member bool QQuick3DLightmapBaker::m_windowCancelRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DLightmapBaker23m_windowCancelRequested(
    QQuick3DLightmapBaker *self) {
  return self->m_windowCancelRequested;
}

//  writes the data member bool
//      QQuick3DLightmapBaker::m_windowCancelRequested
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DLightmapBaker23m_windowCancelRequested(
    QQuick3DLightmapBaker *self,
    bool value) {
  self->m_windowCancelRequested = value;
}
