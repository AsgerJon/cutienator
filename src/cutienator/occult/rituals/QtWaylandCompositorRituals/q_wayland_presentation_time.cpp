//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandpresentationtime_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(wayland_compositor_quick)
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandpresentationtime_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QWaylandPresentationTime that Python can take functions over in. Every QWaylandPresentationTime
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandPresentationTimeCall0)(const void *, int *);
class CuteQWaylandPresentationTime : public QWaylandPresentationTime {
public:
  using QWaylandPresentationTime::QWaylandPresentationTime;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QWaylandPresentationTime10initializeEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QWaylandPresentationTime::initialize()
  void initialize() override {
    if (taken[0]) {
      int handled = 0;
      CuteQWaylandPresentationTimeCall0 call = reinterpret_cast<CuteQWaylandPresentationTimeCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QWaylandPresentationTime::initialize();
  }
};

//  const QMetaObject *QWaylandPresentationTime::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QWaylandPresentationTime10metaObjectEv(
    const QWaylandPresentationTime *self) {
  return self->metaObject();
}

//  void *QWaylandPresentationTime::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QWaylandPresentationTime11qt_metacastEPKc(
    QWaylandPresentationTime *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandPresentationTime::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QWaylandPresentationTime11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandPresentationTime *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandPresentationTime::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QWaylandPresentationTime2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandPresentationTime::tr(s, c, n));
}

//  QWaylandPresentationTimePrivate *QWaylandPresentationTime::d_func()
extern "C" Q_DECL_EXPORT
QWaylandPresentationTimePrivate *ritual_ZN24QWaylandPresentationTime6d_funcEv(
    QWaylandPresentationTime *self) {
  return self->d_func();
}

//  const QWaylandPresentationTimePrivate *QWaylandPresentationTime::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QWaylandPresentationTimePrivate *ritual_ZNK24QWaylandPresentationTime6d_funcEv(
    const QWaylandPresentationTime *self) {
  return self->d_func();
}

//  QWaylandPresentationTime::QWaylandPresentationTime()
extern "C" Q_DECL_EXPORT
QWaylandPresentationTime *ritual_ZN24QWaylandPresentationTimeC1Ev() {
  return new CuteQWaylandPresentationTime();
}

//  QWaylandPresentationTime::QWaylandPresentationTime(QWaylandCompositor
//      *compositor)
extern "C" Q_DECL_EXPORT
QWaylandPresentationTime *ritual_ZN24QWaylandPresentationTimeC1EP18QWaylandCompositor(
    QWaylandCompositor *compositor) {
  return new CuteQWaylandPresentationTime(compositor);
}

//  QWaylandCompositor *QWaylandPresentationTime::compositor() const
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_ZNK24QWaylandPresentationTime10compositorEv(
    const QWaylandPresentationTime *self) {
  return self->compositor();
}

//  void QWaylandPresentationTime::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWaylandPresentationTime10initializeEv(
    QWaylandPresentationTime *self) {
  self->initialize();
}

//  void QWaylandPresentationTime::sendFeedback(QQuickWindow *window, quint64
//      sequence, quint64 tv_sec, quint32 tv_nsec)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWaylandPresentationTime12sendFeedbackEP12QQuickWindowyyj(
    QWaylandPresentationTime *self,
    QQuickWindow *window,
    quint64 sequence,
    quint64 tv_sec,
    quint32 tv_nsec) {
  self->sendFeedback(window, sequence, tv_sec, tv_nsec);
}

//  const struct wl_interface *QWaylandPresentationTime::interface()
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_ZN24QWaylandPresentationTime9interfaceEv() {
  return QWaylandPresentationTime::interface();
}

//  QByteArray QWaylandPresentationTime::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN24QWaylandPresentationTime13interfaceNameEv() {
  return new QByteArray(QWaylandPresentationTime::interfaceName());
}

//  void QWaylandPresentationTime::presented(quint64 sequence, quint64
//      tv_sec, quint32 tv_nsec, quint32 refresh_nsec)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWaylandPresentationTime9presentedEyyjj(
    QWaylandPresentationTime *self,
    quint64 sequence,
    quint64 tv_sec,
    quint32 tv_nsec,
    quint32 refresh_nsec) {
  self->presented(sequence, tv_sec, tv_nsec, refresh_nsec);
}

//  a Python function taken by a CuteQWaylandPresentationTime, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandPresentationTime(
    QWaylandPresentationTime *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandPresentationTime *>(self)->take(key, call);
}

//  void QWaylandPresentationTime::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QWaylandPresentationTime10initializeEv(
    QWaylandPresentationTime *self) {
  self->QWaylandPresentationTime::initialize();
}

#endif  // QT_CONFIG(wayland_compositor_quick)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(wayland_compositor_quick)

//  the QMetaType of QWaylandPresentationTime, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandPresentationTime() {
  return new QMetaType(QMetaType::fromType<QWaylandPresentationTime>());
}

//  the meta-object moc wrote for QWaylandPresentationTime, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandPresentationTime() {
  return &QWaylandPresentationTime::staticMetaObject;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
