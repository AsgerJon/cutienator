//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandxdgshell.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWaylandCompositor/qwaylandxdgshell.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWaylandXdgPopup that Python can take functions over in. Every QWaylandXdgPopup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandXdgPopupCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandXdgPopupCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgPopupCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgPopupCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgPopupCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgPopupCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgPopupCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandXdgPopup : public QWaylandXdgPopup {
public:
  using QWaylandXdgPopup::QWaylandXdgPopup;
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
      int cuteHandled = 0;
      CuteQWaylandXdgPopupCall0 cuteCall = reinterpret_cast<CuteQWaylandXdgPopupCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandXdgPopupCall1 cuteCall = reinterpret_cast<CuteQWaylandXdgPopupCall1>(taken[1]);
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
      CuteQWaylandXdgPopupCall2 cuteCall = reinterpret_cast<CuteQWaylandXdgPopupCall2>(taken[2]);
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
      CuteQWaylandXdgPopupCall3 cuteCall = reinterpret_cast<CuteQWaylandXdgPopupCall3>(taken[3]);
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
      CuteQWaylandXdgPopupCall4 cuteCall = reinterpret_cast<CuteQWaylandXdgPopupCall4>(taken[4]);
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
      CuteQWaylandXdgPopupCall5 cuteCall = reinterpret_cast<CuteQWaylandXdgPopupCall5>(taken[5]);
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
      CuteQWaylandXdgPopupCall6 cuteCall = reinterpret_cast<CuteQWaylandXdgPopupCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandXdgPopup::metaObject();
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
    return QWaylandXdgPopup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandXdgPopup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QWaylandXdgPopup10metaObjectEv(
    const QWaylandXdgPopup *self) {
  return self->metaObject();
}

//  void *QWaylandXdgPopup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QWaylandXdgPopup11qt_metacastEPKc(
    QWaylandXdgPopup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandXdgPopup::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QWaylandXdgPopup11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandXdgPopup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandXdgPopup::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QWaylandXdgPopup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandXdgPopup::tr(s, c, n));
}

//  QWaylandXdgSurface *QWaylandXdgPopup::xdgSurface() const
extern "C" Q_DECL_EXPORT
QWaylandXdgSurface *ritual_ZNK16QWaylandXdgPopup10xdgSurfaceEv(
    const QWaylandXdgPopup *self) {
  return self->xdgSurface();
}

//  QWaylandXdgSurface *QWaylandXdgPopup::parentXdgSurface() const
extern "C" Q_DECL_EXPORT
QWaylandXdgSurface *ritual_ZNK16QWaylandXdgPopup16parentXdgSurfaceEv(
    const QWaylandXdgPopup *self) {
  return self->parentXdgSurface();
}

//  QRect QWaylandXdgPopup::configuredGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK16QWaylandXdgPopup18configuredGeometryEv(
    const QWaylandXdgPopup *self) {
  return new QRect(self->configuredGeometry());
}

//  QRect QWaylandXdgPopup::anchorRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK16QWaylandXdgPopup10anchorRectEv(
    const QWaylandXdgPopup *self) {
  return new QRect(self->anchorRect());
}

//  Qt::Edges QWaylandXdgPopup::anchorEdges() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QWaylandXdgPopup11anchorEdgesEv(
    const QWaylandXdgPopup *self) {
  return static_cast<int>(self->anchorEdges().toInt());
}

//  Qt::Edges QWaylandXdgPopup::gravityEdges() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QWaylandXdgPopup12gravityEdgesEv(
    const QWaylandXdgPopup *self) {
  return static_cast<int>(self->gravityEdges().toInt());
}

//  Qt::Orientations QWaylandXdgPopup::slideConstraints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QWaylandXdgPopup16slideConstraintsEv(
    const QWaylandXdgPopup *self) {
  return static_cast<int>(self->slideConstraints().toInt());
}

//  Qt::Orientations QWaylandXdgPopup::flipConstraints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QWaylandXdgPopup15flipConstraintsEv(
    const QWaylandXdgPopup *self) {
  return static_cast<int>(self->flipConstraints().toInt());
}

//  Qt::Orientations QWaylandXdgPopup::resizeConstraints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QWaylandXdgPopup17resizeConstraintsEv(
    const QWaylandXdgPopup *self) {
  return static_cast<int>(self->resizeConstraints().toInt());
}

//  QPoint QWaylandXdgPopup::offset() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK16QWaylandXdgPopup6offsetEv(const QWaylandXdgPopup *self) {
  return new QPoint(self->offset());
}

//  QSize QWaylandXdgPopup::positionerSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK16QWaylandXdgPopup14positionerSizeEv(
    const QWaylandXdgPopup *self) {
  return new QSize(self->positionerSize());
}

//  QPoint QWaylandXdgPopup::unconstrainedPosition() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK16QWaylandXdgPopup21unconstrainedPositionEv(
    const QWaylandXdgPopup *self) {
  return new QPoint(self->unconstrainedPosition());
}

//  uint QWaylandXdgPopup::sendConfigure(const QRect &geometry)
extern "C" Q_DECL_EXPORT
uint ritual_ZN16QWaylandXdgPopup13sendConfigureERK5QRect(
    QWaylandXdgPopup *self,
    const QRect *geometry) {
  return self->sendConfigure(*geometry);
}

//  void QWaylandXdgPopup::sendPopupDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgPopup13sendPopupDoneEv(QWaylandXdgPopup *self) {
  self->sendPopupDone();
}

//  QWaylandSurfaceRole *QWaylandXdgPopup::role()
extern "C" Q_DECL_EXPORT
QWaylandSurfaceRole *ritual_ZN16QWaylandXdgPopup4roleEv() {
  return QWaylandXdgPopup::role();
}

//  void QWaylandXdgPopup::configuredGeometryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgPopup25configuredGeometryChangedEv(
    QWaylandXdgPopup *self) {
  self->configuredGeometryChanged();
}

//  a Python function taken by a CuteQWaylandXdgPopup, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandXdgPopup(
    QWaylandXdgPopup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandXdgPopup *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandXdgPopup, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandXdgPopup() {
  return &QWaylandXdgPopup::staticMetaObject;
}
