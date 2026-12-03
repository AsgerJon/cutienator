//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/platformsurfacefilter_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: added by hand, instances of
//  templates of the class: 2. Kept as it is when the generator runs again.
#include <Qt3DRender/6.12.0/Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/6.12.0/Qt3DRender/private/platformsurfacefilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtGui/qwindow.h>
#include <QtGui/qoffscreensurface.h>

//  A Qt3DRender::Render::PlatformSurfaceFilter that Python can take functions over in. Every Qt3DRender::Render::PlatformSurfaceFilter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Render_PlatformSurfaceFilterCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Render_PlatformSurfaceFilterCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_PlatformSurfaceFilterCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_PlatformSurfaceFilterCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_PlatformSurfaceFilterCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_PlatformSurfaceFilterCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Render_PlatformSurfaceFilterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_Render_PlatformSurfaceFilter : public Qt3DRender::Render::PlatformSurfaceFilter {
public:
  using Qt3DRender::Render::PlatformSurfaceFilter::PlatformSurfaceFilter;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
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
  //  bool Qt3DRender::Render::PlatformSurfaceFilter::eventFilter(QObject
  //      *obj, QEvent *e)
  bool eventFilter(QObject *obj, QEvent *e) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_PlatformSurfaceFilterCall0 call = reinterpret_cast<CuteQt3DRender_Render_PlatformSurfaceFilterCall0>(taken[0]);
      bool given = call(this, obj, e, &handled);
      if (handled) return given;
    }
    return Qt3DRender::Render::PlatformSurfaceFilter::eventFilter(obj, e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_Render_PlatformSurfaceFilterCall1 call = reinterpret_cast<CuteQt3DRender_Render_PlatformSurfaceFilterCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_Render_PlatformSurfaceFilterCall2 call = reinterpret_cast<CuteQt3DRender_Render_PlatformSurfaceFilterCall2>(taken[2]);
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
      CuteQt3DRender_Render_PlatformSurfaceFilterCall3 call = reinterpret_cast<CuteQt3DRender_Render_PlatformSurfaceFilterCall3>(taken[3]);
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
      CuteQt3DRender_Render_PlatformSurfaceFilterCall4 call = reinterpret_cast<CuteQt3DRender_Render_PlatformSurfaceFilterCall4>(taken[4]);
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
      CuteQt3DRender_Render_PlatformSurfaceFilterCall5 call = reinterpret_cast<CuteQt3DRender_Render_PlatformSurfaceFilterCall5>(taken[5]);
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
      CuteQt3DRender_Render_PlatformSurfaceFilterCall6 call = reinterpret_cast<CuteQt3DRender_Render_PlatformSurfaceFilterCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::Render::PlatformSurfaceFilter::metaObject();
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
    return Qt3DRender::Render::PlatformSurfaceFilter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *Qt3DRender::Render::PlatformSurfaceFilter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender6Render21PlatformSurfaceFilter10metaObjectEv(
    const Qt3DRender::Render::PlatformSurfaceFilter *self) {
  return self->metaObject();
}

//  void *Qt3DRender::Render::PlatformSurfaceFilter::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter11qt_metacastEPKc(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      Qt3DRender::Render::PlatformSurfaceFilter::qt_metacall(QMetaObject::C
//      all a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::Render::PlatformSurfaceFilter::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter2trEPKcS3_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::Render::PlatformSurfaceFilter::tr(s, c, n));
}

//  Qt3DRender::Render::PlatformSurfaceFilter::PlatformSurfaceFilter(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::PlatformSurfaceFilter *ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilterC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DRender_Render_PlatformSurfaceFilter(parent);
}

//  Qt3DRender::Render::PlatformSurfaceFilter::~PlatformSurfaceFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilterD1Ev(
    Qt3DRender::Render::PlatformSurfaceFilter *self) {
  delete self;
}

//  bool Qt3DRender::Render::PlatformSurfaceFilter::eventFilter(QObject *obj,
//      QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter11eventFilterEP7QObjectP6QEvent(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    QObject *obj,
    QEvent *e) {
  return self->eventFilter(obj, e);
}

//  void Qt3DRender::Render::PlatformSurfaceFilter::lockSurface()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter11lockSurfaceEv() {
  Qt3DRender::Render::PlatformSurfaceFilter::lockSurface();
}

//  void Qt3DRender::Render::PlatformSurfaceFilter::releaseSurface()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter14releaseSurfaceEv() {
  Qt3DRender::Render::PlatformSurfaceFilter::releaseSurface();
}

//  bool Qt3DRender::Render::PlatformSurfaceFilter::isSurfaceValid(QSurface
//      *surface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter14isSurfaceValidEP8QSurface(
    QSurface *surface) {
  return Qt3DRender::Render::PlatformSurfaceFilter::isSurfaceValid(surface);
}

//  void Qt3DRender::Render::PlatformSurfaceFilter::markSurfaceAsValid()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter18markSurfaceAsValidEv(
    Qt3DRender::Render::PlatformSurfaceFilter *self) {
  self->markSurfaceAsValid();
}

//  a Python function taken by a CuteQt3DRender_Render_PlatformSurfaceFilter,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_PlatformSurfaceFilter(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_PlatformSurfaceFilter *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::Render::PlatformSurfaceFilter,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_Render_PlatformSurfaceFilter() {
  return &Qt3DRender::Render::PlatformSurfaceFilter::staticMetaObject;
}

//  bool Qt3DRender::Render::PlatformSurfaceFilter::eventFilter(QObject *obj,
//      QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10Qt3DRender6Render21PlatformSurfaceFilter11eventFilterEP7QObjectP6QEvent(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    QObject *obj,
    QEvent *e) {
  return self->Qt3DRender::Render::PlatformSurfaceFilter::eventFilter(
      obj,
      e);
}

//  void
//      Qt3DRender::Render::PlatformSurfaceFilter::setSurface<QWindow>(QWindow
//      *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter10setSurfaceI7QWindowEEvPT_(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    QWindow *surface) {
  self->setSurface<QWindow>(surface);
}

//  void
//      Qt3DRender::Render::PlatformSurfaceFilter::setSurface<QOffscreenSurface>(QOffscreenSurface
//      *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render21PlatformSurfaceFilter10setSurfaceI17QOffscreenSurfaceEEvPT_(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    QOffscreenSurface *surface) {
  self->setSurface<QOffscreenSurface>(surface);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSurface *
//      Qt3DRender::Render::PlatformSurfaceFilter::m_surface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_10Qt3DRender6Render21PlatformSurfaceFilter9m_surface(
    Qt3DRender::Render::PlatformSurfaceFilter *self) {
  return self->m_surface;
}

//  writes the data member QSurface *
//      Qt3DRender::Render::PlatformSurfaceFilter::m_surface
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render21PlatformSurfaceFilter9m_surface(
    Qt3DRender::Render::PlatformSurfaceFilter *self,
    QSurface *value) {
  self->m_surface = value;
}
