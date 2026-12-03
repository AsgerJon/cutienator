//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qoffscreensurface.h, Qt 6.12.0. Edited by hand on 2026-11-25: added
//  by hand, instances of templates of the class: 1. Kept as it is when the
//  generator runs again.
#include <QtGui/qoffscreensurface.h>
#include <QtCore/qstring.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtGui/qoffscreensurface_platform.h>

//  A QOffscreenSurface that Python can take functions over in. Every QOffscreenSurface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQOffscreenSurfaceCall0)(const void *, int *);
typedef const QSurfaceFormat * (*CuteQOffscreenSurfaceCall1)(const void *, int *);
typedef const QSize * (*CuteQOffscreenSurfaceCall2)(const void *, int *);
typedef void * (*CuteQOffscreenSurfaceCall3)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOffscreenSurfaceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOffscreenSurfaceCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOffscreenSurfaceCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOffscreenSurfaceCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOffscreenSurfaceCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOffscreenSurfaceCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOffscreenSurfaceCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOffscreenSurface : public QOffscreenSurface {
public:
  using QOffscreenSurface::QOffscreenSurface;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface13surfaceHandleEv")) {
      taken[3] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  SurfaceType QOffscreenSurface::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall0 call = reinterpret_cast<CuteQOffscreenSurfaceCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSurface::SurfaceType>(given);
    }
    return QOffscreenSurface::surfaceType();
  }

  //  QSurfaceFormat QOffscreenSurface::format() const
  QSurfaceFormat format() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall1 call = reinterpret_cast<CuteQOffscreenSurfaceCall1>(taken[1]);
      const QSurfaceFormat * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QOffscreenSurface::format();
  }

  //  QSize QOffscreenSurface::size() const
  QSize size() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall2 call = reinterpret_cast<CuteQOffscreenSurfaceCall2>(taken[2]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QOffscreenSurface::size();
  }

  //  QPlatformSurface *QOffscreenSurface::surfaceHandle() const
  QPlatformSurface *surfaceHandle() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall3 call = reinterpret_cast<CuteQOffscreenSurfaceCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPlatformSurface *>(given);
    }
    return QOffscreenSurface::surfaceHandle();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall4 call = reinterpret_cast<CuteQOffscreenSurfaceCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall5 call = reinterpret_cast<CuteQOffscreenSurfaceCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall6 call = reinterpret_cast<CuteQOffscreenSurfaceCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall7 call = reinterpret_cast<CuteQOffscreenSurfaceCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall8 call = reinterpret_cast<CuteQOffscreenSurfaceCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall9 call = reinterpret_cast<CuteQOffscreenSurfaceCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQOffscreenSurfaceCall10 call = reinterpret_cast<CuteQOffscreenSurfaceCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QOffscreenSurface::metaObject();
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
    return QOffscreenSurface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOffscreenSurface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QOffscreenSurface10metaObjectEv(
    const QOffscreenSurface *self) {
  return self->metaObject();
}

//  void *QOffscreenSurface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QOffscreenSurface11qt_metacastEPKc(
    QOffscreenSurface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOffscreenSurface::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QOffscreenSurface11qt_metacallEN11QMetaObject4CallEiPPv(
    QOffscreenSurface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOffscreenSurface::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QOffscreenSurface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOffscreenSurface::tr(s, c, n));
}

//  QOffscreenSurfacePrivate *QOffscreenSurface::d_func()
extern "C" Q_DECL_EXPORT
QOffscreenSurfacePrivate *ritual_ZN17QOffscreenSurface6d_funcEv(
    QOffscreenSurface *self) {
  return self->d_func();
}

//  const QOffscreenSurfacePrivate *QOffscreenSurface::d_func() const
extern "C" Q_DECL_EXPORT
const QOffscreenSurfacePrivate *ritual_ZNK17QOffscreenSurface6d_funcEv(
    const QOffscreenSurface *self) {
  return self->d_func();
}

//  QOffscreenSurface::QOffscreenSurface(QScreen *screen, QObject *parent)
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_ZN17QOffscreenSurfaceC1EP7QScreenP7QObject(
    QScreen *screen,
    QObject *parent) {
  return new CuteQOffscreenSurface(screen, parent);
}

//  QOffscreenSurface::~QOffscreenSurface()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOffscreenSurfaceD1Ev(QOffscreenSurface *self) {
  delete self;
}

//  SurfaceType QOffscreenSurface::surfaceType() const
extern "C" Q_DECL_EXPORT
QSurface::SurfaceType ritual_ZNK17QOffscreenSurface11surfaceTypeEv(
    const QOffscreenSurface *self) {
  return self->surfaceType();
}

//  void QOffscreenSurface::create()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOffscreenSurface6createEv(QOffscreenSurface *self) {
  self->create();
}

//  void QOffscreenSurface::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOffscreenSurface7destroyEv(QOffscreenSurface *self) {
  self->destroy();
}

//  bool QOffscreenSurface::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QOffscreenSurface7isValidEv(const QOffscreenSurface *self) {
  return self->isValid();
}

//  void QOffscreenSurface::setFormat(const QSurfaceFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOffscreenSurface9setFormatERK14QSurfaceFormat(
    QOffscreenSurface *self,
    const QSurfaceFormat *format) {
  self->setFormat(*format);
}

//  QSurfaceFormat QOffscreenSurface::format() const
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_ZNK17QOffscreenSurface6formatEv(
    const QOffscreenSurface *self) {
  return new QSurfaceFormat(self->format());
}

//  QSurfaceFormat QOffscreenSurface::requestedFormat() const
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_ZNK17QOffscreenSurface15requestedFormatEv(
    const QOffscreenSurface *self) {
  return new QSurfaceFormat(self->requestedFormat());
}

//  QSize QOffscreenSurface::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK17QOffscreenSurface4sizeEv(const QOffscreenSurface *self) {
  return new QSize(self->size());
}

//  QScreen *QOffscreenSurface::screen() const
extern "C" Q_DECL_EXPORT
QScreen *ritual_ZNK17QOffscreenSurface6screenEv(
    const QOffscreenSurface *self) {
  return self->screen();
}

//  void QOffscreenSurface::setScreen(QScreen *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOffscreenSurface9setScreenEP7QScreen(
    QOffscreenSurface *self,
    QScreen *screen) {
  self->setScreen(screen);
}

//  QPlatformOffscreenSurface *QOffscreenSurface::handle() const
extern "C" Q_DECL_EXPORT
QPlatformOffscreenSurface *ritual_ZNK17QOffscreenSurface6handleEv(
    const QOffscreenSurface *self) {
  return self->handle();
}

//  void *QOffscreenSurface::resolveInterface(const char *name, int revision)
//      const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK17QOffscreenSurface16resolveInterfaceEPKci(
    const QOffscreenSurface *self,
    const char *name,
    int revision) {
  return self->resolveInterface(name, revision);
}

//  void QOffscreenSurface::screenChanged(QScreen *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOffscreenSurface13screenChangedEP7QScreen(
    QOffscreenSurface *self,
    QScreen *screen) {
  self->screenChanged(screen);
}

//  void QOffscreenSurface::screenDestroyed(QObject *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QOffscreenSurface15screenDestroyedEP7QObject(
    QOffscreenSurface *self,
    QObject *screen) {
  self->screenDestroyed(screen);
}

//  QPlatformSurface *QOffscreenSurface::surfaceHandle() const
extern "C" Q_DECL_EXPORT
QPlatformSurface *ritual_ZNK17QOffscreenSurface13surfaceHandleEv(
    const QOffscreenSurface *self) {
  return self->surfaceHandle();
}

//  QOffscreenSurface as the QSurface it is built on
extern "C" Q_DECL_EXPORT
QSurface *ritual_cast_QOffscreenSurface_QSurface(QOffscreenSurface *self) {
  return static_cast<QSurface *>(self);
}

//  a Python function taken by a CuteQOffscreenSurface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOffscreenSurface(
    QOffscreenSurface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOffscreenSurface *>(self)->take(key, call);
}

//  the method list moc wrote for QOffscreenSurface, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOffscreenSurface() {
  return &QOffscreenSurface::staticMetaObject;
}

//  SurfaceType QOffscreenSurface::surfaceType() const
extern "C" Q_DECL_EXPORT
QSurface::SurfaceType ritual_own_ZNK17QOffscreenSurface11surfaceTypeEv(
    const QOffscreenSurface *self) {
  return self->QOffscreenSurface::surfaceType();
}

//  QSurfaceFormat QOffscreenSurface::format() const
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_own_ZNK17QOffscreenSurface6formatEv(
    const QOffscreenSurface *self) {
  return new QSurfaceFormat(self->QOffscreenSurface::format());
}

//  QSize QOffscreenSurface::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK17QOffscreenSurface4sizeEv(
    const QOffscreenSurface *self) {
  return new QSize(self->QOffscreenSurface::size());
}

//  QPlatformSurface *QOffscreenSurface::surfaceHandle() const
extern "C" Q_DECL_EXPORT
QPlatformSurface *ritual_own_ZNK17QOffscreenSurface13surfaceHandleEv(
    const QOffscreenSurface *self) {
  return self->QOffscreenSurface::surfaceHandle();
}

#if defined(Q_OS_ANDROID)
//  QNativeInterface::QAndroidOffscreenSurface
//      *QOffscreenSurface::nativeInterface<QNativeInterface::QAndroidOffscreenSurface>()
//      const
extern "C" Q_DECL_EXPORT
QNativeInterface::QAndroidOffscreenSurface *ritual_ZNK17QOffscreenSurface15nativeInterfaceIN16QNativeInterface24QAndroidOffscreenSurfaceENS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v(
    const QOffscreenSurface *self) {
  return self->nativeInterface<QNativeInterface::QAndroidOffscreenSurface>();
}
#endif  // defined(Q_OS_ANDROID)
