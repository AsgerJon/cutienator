//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/spi/qgstreamervideosource.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/qtmultimediaglobal.h>
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#if QT_CONFIG(gstreamer_qt_api)
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/spi/qgstreamervideosource.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QGStreamerVideoSource that Python can take functions over in. Every QGStreamerVideoSource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGStreamerVideoSourceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGStreamerVideoSourceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGStreamerVideoSourceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGStreamerVideoSourceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGStreamerVideoSourceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGStreamerVideoSourceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGStreamerVideoSourceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGStreamerVideoSource : public QGStreamerVideoSource {
public:
  using QGStreamerVideoSource::QGStreamerVideoSource;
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
      CuteQGStreamerVideoSourceCall0 call = reinterpret_cast<CuteQGStreamerVideoSourceCall0>(taken[0]);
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
      CuteQGStreamerVideoSourceCall1 call = reinterpret_cast<CuteQGStreamerVideoSourceCall1>(taken[1]);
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
      CuteQGStreamerVideoSourceCall2 call = reinterpret_cast<CuteQGStreamerVideoSourceCall2>(taken[2]);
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
      CuteQGStreamerVideoSourceCall3 call = reinterpret_cast<CuteQGStreamerVideoSourceCall3>(taken[3]);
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
      CuteQGStreamerVideoSourceCall4 call = reinterpret_cast<CuteQGStreamerVideoSourceCall4>(taken[4]);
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
      CuteQGStreamerVideoSourceCall5 call = reinterpret_cast<CuteQGStreamerVideoSourceCall5>(taken[5]);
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
      CuteQGStreamerVideoSourceCall6 call = reinterpret_cast<CuteQGStreamerVideoSourceCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QGStreamerVideoSource::metaObject();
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
    return QGStreamerVideoSource::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGStreamerVideoSource::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QGStreamerVideoSource10metaObjectEv(
    const QGStreamerVideoSource *self) {
  return self->metaObject();
}

//  void *QGStreamerVideoSource::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QGStreamerVideoSource11qt_metacastEPKc(
    QGStreamerVideoSource *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGStreamerVideoSource::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QGStreamerVideoSource11qt_metacallEN11QMetaObject4CallEiPPv(
    QGStreamerVideoSource *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGStreamerVideoSource::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QGStreamerVideoSource2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGStreamerVideoSource::tr(s, c, n));
}

//  QGStreamerVideoSource::QGStreamerVideoSource(const QString
//      &gstBinDescription, QObject *parent)
extern "C" Q_DECL_EXPORT
QGStreamerVideoSource *ritual_ZN21QGStreamerVideoSourceC1ERK7QStringP7QObject(
    const QString *gstBinDescription,
    QObject *parent) {
  return new CuteQGStreamerVideoSource(*gstBinDescription, parent);
}

//  QGStreamerVideoSource::QGStreamerVideoSource(GstElement *gstElement,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QGStreamerVideoSource *ritual_ZN21QGStreamerVideoSourceC1EP11_GstElementP7QObject(
    GstElement *gstElement,
    QObject *parent) {
  return new CuteQGStreamerVideoSource(gstElement, parent);
}

//  QGStreamerVideoSource::~QGStreamerVideoSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGStreamerVideoSourceD1Ev(QGStreamerVideoSource *self) {
  delete self;
}

//  bool QGStreamerVideoSource::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGStreamerVideoSource8isActiveEv(
    const QGStreamerVideoSource *self) {
  return self->isActive();
}

//  QString QGStreamerVideoSource::gstBinDescription() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QGStreamerVideoSource17gstBinDescriptionEv(
    const QGStreamerVideoSource *self) {
  return new QString(self->gstBinDescription());
}

//  GstElement *QGStreamerVideoSource::gstElement() const
extern "C" Q_DECL_EXPORT
GstElement *ritual_ZNK21QGStreamerVideoSource10gstElementEv(
    const QGStreamerVideoSource *self) {
  return self->gstElement();
}

//  QMediaCaptureSession *QGStreamerVideoSource::captureSession() const
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_ZNK21QGStreamerVideoSource14captureSessionEv(
    const QGStreamerVideoSource *self) {
  return self->captureSession();
}

//  void QGStreamerVideoSource::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGStreamerVideoSource9setActiveEb(
    QGStreamerVideoSource *self,
    bool active) {
  self->setActive(active);
}

//  void QGStreamerVideoSource::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGStreamerVideoSource5startEv(QGStreamerVideoSource *self) {
  self->start();
}

//  void QGStreamerVideoSource::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGStreamerVideoSource4stopEv(QGStreamerVideoSource *self) {
  self->stop();
}

//  void QGStreamerVideoSource::activeChanged(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGStreamerVideoSource13activeChangedEb(
    QGStreamerVideoSource *self,
    bool active) {
  self->activeChanged(active);
}

//  QGStreamerVideoSource::QGStreamerVideoSource(QObject *parent)
extern "C" Q_DECL_EXPORT
QGStreamerVideoSource *ritual_ZN21QGStreamerVideoSourceC1EP7QObject(
    QObject *parent) {
  return new CuteQGStreamerVideoSource(parent);
}

//  QPlatformCamera *QGStreamerVideoSource::platformVideoSource() const
extern "C" Q_DECL_EXPORT
QPlatformCamera *ritual_ZNK21QGStreamerVideoSource19platformVideoSourceEv(
    const QGStreamerVideoSource *self) {
  return self->platformVideoSource();
}

//  void QGStreamerVideoSource::setCaptureSession(QMediaCaptureSession
//      *session)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGStreamerVideoSource17setCaptureSessionEP20QMediaCaptureSession(
    QGStreamerVideoSource *self,
    QMediaCaptureSession *session) {
  self->setCaptureSession(session);
}

//  QGStreamerVideoSourcePrivate *QGStreamerVideoSource::d_func()
extern "C" Q_DECL_EXPORT
QGStreamerVideoSourcePrivate *ritual_ZN21QGStreamerVideoSource6d_funcEv(
    QGStreamerVideoSource *self) {
  return self->d_func();
}

//  const QGStreamerVideoSourcePrivate *QGStreamerVideoSource::d_func() const
extern "C" Q_DECL_EXPORT
const QGStreamerVideoSourcePrivate *ritual_ZNK21QGStreamerVideoSource6d_funcEv(
    const QGStreamerVideoSource *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGStreamerVideoSource, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGStreamerVideoSource(
    QGStreamerVideoSource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGStreamerVideoSource *>(self)->take(key, call);
}

//  the method list moc wrote for QGStreamerVideoSource, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGStreamerVideoSource() {
  return &QGStreamerVideoSource::staticMetaObject;
}

#endif  // QT_CONFIG(gstreamer_qt_api)
