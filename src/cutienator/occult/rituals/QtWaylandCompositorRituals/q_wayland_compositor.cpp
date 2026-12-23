//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandcompositor.h, Qt 6.12.0. Changes made here
//  are lost, save the look at some properties ('cuteChecked'), written by
//  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandcompositor.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtWaylandCompositor/qwaylandclient.h>
#include <QtWaylandCompositor/qwaylandsurface.h>
#include <QtWaylandCompositor/qwaylandoutput.h>
#include <QtWaylandCompositor/qwaylandbufferref.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QVector>
#include <QtWaylandCompositor/QWaylandCompositor>

//  Only a class built on QWaylandCompositor may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWaylandCompositor : QWaylandCompositor {
  using QWaylandCompositor::retainedSelectionReceived;
  using QWaylandCompositor::createSeat;
  using QWaylandCompositor::createPointerDevice;
  using QWaylandCompositor::createKeyboardDevice;
  using QWaylandCompositor::createTouchDevice;
};

//  A QWaylandCompositor that Python can take functions over in. Every QWaylandCompositor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandCompositorCall0)(const void *, int *);
typedef void (*CuteQWaylandCompositorCall1)(const void *, QWaylandSurfaceGrabber *, const QWaylandBufferRef *, int *);
typedef void (*CuteQWaylandCompositorCall2)(const void *, QMimeData *, int *);
typedef void * (*CuteQWaylandCompositorCall3)(const void *, int *);
typedef void * (*CuteQWaylandCompositorCall4)(const void *, QWaylandSeat *, int *);
typedef void * (*CuteQWaylandCompositorCall5)(const void *, QWaylandSeat *, int *);
typedef void * (*CuteQWaylandCompositorCall6)(const void *, QWaylandSeat *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandCompositorCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandCompositorCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandCompositorCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandCompositorCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandCompositorCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandCompositorCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandCompositorCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandCompositor : public QWaylandCompositor {
public:
  using QWaylandCompositor::QWaylandCompositor;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18QWaylandCompositor6createEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QWaylandCompositor11grabSurfaceEP22QWaylandSurfaceGrabberRK17QWaylandBufferRef")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QWaylandCompositor25retainedSelectionReceivedEP9QMimeData")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QWaylandCompositor10createSeatEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QWaylandCompositor19createPointerDeviceEP12QWaylandSeat")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QWaylandCompositor20createKeyboardDeviceEP12QWaylandSeat")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18QWaylandCompositor17createTouchDeviceEP12QWaylandSeat")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QWaylandCompositor::create()
  void create() override {
    if (taken[0]) {
      int handled = 0;
      CuteQWaylandCompositorCall0 call = reinterpret_cast<CuteQWaylandCompositorCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QWaylandCompositor::create();
  }

  //  void QWaylandCompositor::grabSurface(QWaylandSurfaceGrabber *grabber,
  //      const QWaylandBufferRef &buffer)
  void grabSurface(
      QWaylandSurfaceGrabber *grabber,
      const QWaylandBufferRef &buffer) override {
    if (taken[1]) {
      int handled = 0;
      CuteQWaylandCompositorCall1 call = reinterpret_cast<CuteQWaylandCompositorCall1>(taken[1]);
      call(this, grabber, &buffer, &handled);
      if (handled) return;
    }
    QWaylandCompositor::grabSurface(grabber, buffer);
  }

  //  void QWaylandCompositor::retainedSelectionReceived(QMimeData
  //      *mimeData)
  void retainedSelectionReceived(QMimeData *mimeData) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWaylandCompositorCall2 call = reinterpret_cast<CuteQWaylandCompositorCall2>(taken[2]);
      call(this, mimeData, &handled);
      if (handled) return;
    }
    QWaylandCompositor::retainedSelectionReceived(mimeData);
  }

  //  QWaylandSeat *QWaylandCompositor::createSeat()
  QWaylandSeat *createSeat() override {
    if (taken[3]) {
      int handled = 0;
      CuteQWaylandCompositorCall3 call = reinterpret_cast<CuteQWaylandCompositorCall3>(taken[3]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWaylandSeat *>(given);
    }
    return QWaylandCompositor::createSeat();
  }

  //  QWaylandPointer *QWaylandCompositor::createPointerDevice(QWaylandSeat
  //      *seat)
  QWaylandPointer *createPointerDevice(QWaylandSeat *seat) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWaylandCompositorCall4 call = reinterpret_cast<CuteQWaylandCompositorCall4>(taken[4]);
      void * given = call(this, seat, &handled);
      if (handled) return static_cast<QWaylandPointer *>(given);
    }
    return QWaylandCompositor::createPointerDevice(seat);
  }

  //  QWaylandKeyboard
  //      *QWaylandCompositor::createKeyboardDevice(QWaylandSeat *seat)
  QWaylandKeyboard *createKeyboardDevice(QWaylandSeat *seat) override {
    if (taken[5]) {
      int handled = 0;
      CuteQWaylandCompositorCall5 call = reinterpret_cast<CuteQWaylandCompositorCall5>(taken[5]);
      void * given = call(this, seat, &handled);
      if (handled) return static_cast<QWaylandKeyboard *>(given);
    }
    return QWaylandCompositor::createKeyboardDevice(seat);
  }

  //  QWaylandTouch *QWaylandCompositor::createTouchDevice(QWaylandSeat
  //      *seat)
  QWaylandTouch *createTouchDevice(QWaylandSeat *seat) override {
    if (taken[6]) {
      int handled = 0;
      CuteQWaylandCompositorCall6 call = reinterpret_cast<CuteQWaylandCompositorCall6>(taken[6]);
      void * given = call(this, seat, &handled);
      if (handled) return static_cast<QWaylandTouch *>(given);
    }
    return QWaylandCompositor::createTouchDevice(seat);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQWaylandCompositorCall7 call = reinterpret_cast<CuteQWaylandCompositorCall7>(taken[7]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQWaylandCompositorCall8 call = reinterpret_cast<CuteQWaylandCompositorCall8>(taken[8]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQWaylandCompositorCall9 call = reinterpret_cast<CuteQWaylandCompositorCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQWaylandCompositorCall10 call = reinterpret_cast<CuteQWaylandCompositorCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQWaylandCompositorCall11 call = reinterpret_cast<CuteQWaylandCompositorCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQWaylandCompositorCall12 call = reinterpret_cast<CuteQWaylandCompositorCall12>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      CuteQWaylandCompositorCall13 call = reinterpret_cast<CuteQWaylandCompositorCall13>(taken[13]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QWaylandCompositor::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return QWaylandCompositor::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandCompositor::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QWaylandCompositor10metaObjectEv(
    const QWaylandCompositor *self) {
  return self->metaObject();
}

//  void *QWaylandCompositor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QWaylandCompositor11qt_metacastEPKc(
    QWaylandCompositor *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandCompositor::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QWaylandCompositor11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandCompositor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandCompositor::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QWaylandCompositor2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandCompositor::tr(s, c, n));
}




//  QWaylandCompositor::QWaylandCompositor(QObject *parent)
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_ZN18QWaylandCompositorC1EP7QObject(
    QObject *parent) {
  return new CuteQWaylandCompositor(parent);
}

//  QWaylandCompositor::~QWaylandCompositor()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositorD1Ev(QWaylandCompositor *self) {
  delete self;
}

//  void QWaylandCompositor::create()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor6createEv(QWaylandCompositor *self) {
  self->create();
}

//  bool QWaylandCompositor::isCreated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QWaylandCompositor9isCreatedEv(
    const QWaylandCompositor *self) {
  return self->isCreated();
}

//  void QWaylandCompositor::setSocketName(const QByteArray &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor13setSocketNameERK10QByteArray(
    QWaylandCompositor *self,
    const QByteArray *name) {
  self->setSocketName(*name);
}

//  QByteArray QWaylandCompositor::socketName() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QWaylandCompositor10socketNameEv(
    const QWaylandCompositor *self) {
  return new QByteArray(self->socketName());
}

//  void QWaylandCompositor::addSocketDescriptor(int fd)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor19addSocketDescriptorEi(
    QWaylandCompositor *self,
    int fd) {
  self->addSocketDescriptor(fd);
}

//  ::wl_display *QWaylandCompositor::display() const
extern "C" Q_DECL_EXPORT
::wl_display *ritual_ZNK18QWaylandCompositor7displayEv(
    const QWaylandCompositor *self) {
  return self->display();
}

//  uint32_t QWaylandCompositor::nextSerial()
extern "C" Q_DECL_EXPORT
uint32_t ritual_ZN18QWaylandCompositor10nextSerialEv(
    QWaylandCompositor *self) {
  return self->nextSerial();
}

//  QList<QWaylandClient *> QWaylandCompositor::clients() const
extern "C" Q_DECL_EXPORT
QList<QWaylandClient *> *ritual_ZNK18QWaylandCompositor7clientsEv(
    const QWaylandCompositor *self) {
  return new QList<QWaylandClient *>(self->clients());
}

//  void QWaylandCompositor::destroyClientForSurface(QWaylandSurface
//      *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor23destroyClientForSurfaceEP15QWaylandSurface(
    QWaylandCompositor *self,
    QWaylandSurface *surface) {
  self->destroyClientForSurface(surface);
}

//  void QWaylandCompositor::destroyClient(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor13destroyClientEP14QWaylandClient(
    QWaylandCompositor *self,
    QWaylandClient *client) {
  self->destroyClient(client);
}

//  QList<QWaylandSurface *> QWaylandCompositor::surfaces() const
extern "C" Q_DECL_EXPORT
QList<QWaylandSurface *> *ritual_ZNK18QWaylandCompositor8surfacesEv(
    const QWaylandCompositor *self) {
  return new QList<QWaylandSurface *>(self->surfaces());
}

//  QList<QWaylandSurface *>
//      QWaylandCompositor::surfacesForClient(QWaylandClient *client) const
extern "C" Q_DECL_EXPORT
QList<QWaylandSurface *> *ritual_ZNK18QWaylandCompositor17surfacesForClientEP14QWaylandClient(
    const QWaylandCompositor *self,
    QWaylandClient *client) {
  return new QList<QWaylandSurface *>(self->surfacesForClient(client));
}

//  QWaylandOutput *QWaylandCompositor::outputFor(QWindow *window) const
extern "C" Q_DECL_EXPORT
QWaylandOutput *ritual_ZNK18QWaylandCompositor9outputForEP7QWindow(
    const QWaylandCompositor *self,
    QWindow *window) {
  return self->outputFor(window);
}

//  QWaylandOutput *QWaylandCompositor::defaultOutput() const
extern "C" Q_DECL_EXPORT
QWaylandOutput *ritual_ZNK18QWaylandCompositor13defaultOutputEv(
    const QWaylandCompositor *self) {
  return self->defaultOutput();
}

//  void QWaylandCompositor::setDefaultOutput(QWaylandOutput *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor16setDefaultOutputEP14QWaylandOutput(
    QWaylandCompositor *self,
    QWaylandOutput *output) {
  self->setDefaultOutput(output);
}

//  QList<QWaylandOutput *> QWaylandCompositor::outputs() const
extern "C" Q_DECL_EXPORT
QList<QWaylandOutput *> *ritual_ZNK18QWaylandCompositor7outputsEv(
    const QWaylandCompositor *self) {
  return new QList<QWaylandOutput *>(self->outputs());
}

//  uint QWaylandCompositor::currentTimeMsecs() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK18QWaylandCompositor16currentTimeMsecsEv(
    const QWaylandCompositor *self) {
  return self->currentTimeMsecs();
}

//  void QWaylandCompositor::setRetainedSelectionEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor27setRetainedSelectionEnabledEb(
    QWaylandCompositor *self,
    bool enabled) {
  self->setRetainedSelectionEnabled(enabled);
}

//  bool QWaylandCompositor::retainedSelectionEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QWaylandCompositor24retainedSelectionEnabledEv(
    const QWaylandCompositor *self) {
  return self->retainedSelectionEnabled();
}

//  void QWaylandCompositor::overrideSelection(const QMimeData *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor17overrideSelectionEPK9QMimeData(
    QWaylandCompositor *self,
    const QMimeData *data) {
  self->overrideSelection(data);
}

//  QWaylandSeat *QWaylandCompositor::defaultSeat() const
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZNK18QWaylandCompositor11defaultSeatEv(
    const QWaylandCompositor *self) {
  return self->defaultSeat();
}

//  QWaylandSeat *QWaylandCompositor::seatFor(QInputEvent *inputEvent)
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZN18QWaylandCompositor7seatForEP11QInputEvent(
    QWaylandCompositor *self,
    QInputEvent *inputEvent) {
  return self->seatFor(inputEvent);
}

//  bool QWaylandCompositor::useHardwareIntegrationExtension() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QWaylandCompositor31useHardwareIntegrationExtensionEv(
    const QWaylandCompositor *self) {
  return self->useHardwareIntegrationExtension();
}

//  void QWaylandCompositor::setUseHardwareIntegrationExtension(bool use)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor34setUseHardwareIntegrationExtensionEb(
    QWaylandCompositor *self,
    bool use) {
  self->setUseHardwareIntegrationExtension(use);
}

//  QVector<ShmFormat> QWaylandCompositor::additionalShmFormats() const
extern "C" Q_DECL_EXPORT
QVector<QWaylandCompositor::ShmFormat> *ritual_ZNK18QWaylandCompositor20additionalShmFormatsEv(
    const QWaylandCompositor *self) {
  return new QVector<QWaylandCompositor::ShmFormat>(
      self->additionalShmFormats());
}

//  void QWaylandCompositor::setAdditionalShmFormats(const QVector<ShmFormat>
//      &additionalShmFormats)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor23setAdditionalShmFormatsERK5QListINS_9ShmFormatEE(
    QWaylandCompositor *self,
    const QVector<QWaylandCompositor::ShmFormat> *additionalShmFormats) {
  self->setAdditionalShmFormats(*additionalShmFormats);
}

//  void QWaylandCompositor::grabSurface(QWaylandSurfaceGrabber *grabber,
//      const QWaylandBufferRef &buffer)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor11grabSurfaceEP22QWaylandSurfaceGrabberRK17QWaylandBufferRef(
    QWaylandCompositor *self,
    QWaylandSurfaceGrabber *grabber,
    const QWaylandBufferRef *buffer) {
  self->grabSurface(grabber, *buffer);
}

//  void QWaylandCompositor::processWaylandEvents()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor20processWaylandEventsEv(
    QWaylandCompositor *self) {
  self->processWaylandEvents();
}


//  void QWaylandCompositor::createdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor14createdChangedEv(
    QWaylandCompositor *self) {
  self->createdChanged();
}

//  void QWaylandCompositor::socketNameChanged(const QByteArray &socketName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor17socketNameChangedERK10QByteArray(
    QWaylandCompositor *self,
    const QByteArray *socketName) {
  self->socketNameChanged(*socketName);
}

//  void QWaylandCompositor::retainedSelectionChanged(bool retainedSelection)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor24retainedSelectionChangedEb(
    QWaylandCompositor *self,
    bool retainedSelection) {
  self->retainedSelectionChanged(retainedSelection);
}

//  void QWaylandCompositor::surfaceRequested(QWaylandClient *client, uint
//      id, int version)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor16surfaceRequestedEP14QWaylandClientji(
    QWaylandCompositor *self,
    QWaylandClient *client,
    uint id,
    int version) {
  self->surfaceRequested(client, id, version);
}

//  void QWaylandCompositor::surfaceCreated(QWaylandSurface *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor14surfaceCreatedEP15QWaylandSurface(
    QWaylandCompositor *self,
    QWaylandSurface *surface) {
  self->surfaceCreated(surface);
}

//  void QWaylandCompositor::surfaceAboutToBeDestroyed(QWaylandSurface
//      *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor25surfaceAboutToBeDestroyedEP15QWaylandSurface(
    QWaylandCompositor *self,
    QWaylandSurface *surface) {
  self->surfaceAboutToBeDestroyed(surface);
}

//  void QWaylandCompositor::subsurfaceChanged(QWaylandSurface *child,
//      QWaylandSurface *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor17subsurfaceChangedEP15QWaylandSurfaceS1_(
    QWaylandCompositor *self,
    QWaylandSurface *child,
    QWaylandSurface *parent) {
  self->subsurfaceChanged(child, parent);
}

//  void QWaylandCompositor::defaultOutputChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor20defaultOutputChangedEv(
    QWaylandCompositor *self) {
  self->defaultOutputChanged();
}

//  void QWaylandCompositor::defaultSeatChanged(QWaylandSeat *newDevice,
//      QWaylandSeat *oldDevice)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor18defaultSeatChangedEP12QWaylandSeatS1_(
    QWaylandCompositor *self,
    QWaylandSeat *newDevice,
    QWaylandSeat *oldDevice) {
  self->defaultSeatChanged(newDevice, oldDevice);
}

//  void QWaylandCompositor::useHardwareIntegrationExtensionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor38useHardwareIntegrationExtensionChangedEv(
    QWaylandCompositor *self) {
  self->useHardwareIntegrationExtensionChanged();
}

//  void QWaylandCompositor::outputAdded(QWaylandOutput *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor11outputAddedEP14QWaylandOutput(
    QWaylandCompositor *self,
    QWaylandOutput *output) {
  self->outputAdded(output);
}

//  void QWaylandCompositor::outputRemoved(QWaylandOutput *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor13outputRemovedEP14QWaylandOutput(
    QWaylandCompositor *self,
    QWaylandOutput *output) {
  self->outputRemoved(output);
}

//  void QWaylandCompositor::additionalShmFormatsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor27additionalShmFormatsChangedEv(
    QWaylandCompositor *self) {
  self->additionalShmFormatsChanged();
}

//  void QWaylandCompositor::retainedSelectionReceived(QMimeData *mimeData)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandCompositor25retainedSelectionReceivedEP9QMimeData(
    QWaylandCompositor *self,
    QMimeData *mimeData) {
  self->retainedSelectionReceived(mimeData);
}

//  QWaylandSeat *QWaylandCompositor::createSeat()
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZN18QWaylandCompositor10createSeatEv(
    QWaylandCompositor *self) {
  return self->createSeat();
}

//  QWaylandPointer *QWaylandCompositor::createPointerDevice(QWaylandSeat
//      *seat)
extern "C" Q_DECL_EXPORT
QWaylandPointer *ritual_ZN18QWaylandCompositor19createPointerDeviceEP12QWaylandSeat(
    QWaylandCompositor *self,
    QWaylandSeat *seat) {
  return self->createPointerDevice(seat);
}

//  QWaylandKeyboard *QWaylandCompositor::createKeyboardDevice(QWaylandSeat
//      *seat)
extern "C" Q_DECL_EXPORT
QWaylandKeyboard *ritual_ZN18QWaylandCompositor20createKeyboardDeviceEP12QWaylandSeat(
    QWaylandCompositor *self,
    QWaylandSeat *seat) {
  return self->createKeyboardDevice(seat);
}

//  QWaylandTouch *QWaylandCompositor::createTouchDevice(QWaylandSeat *seat)
extern "C" Q_DECL_EXPORT
QWaylandTouch *ritual_ZN18QWaylandCompositor17createTouchDeviceEP12QWaylandSeat(
    QWaylandCompositor *self,
    QWaylandSeat *seat) {
  return self->createTouchDevice(seat);
}

//  QWaylandCompositor::QWaylandCompositor(QWaylandCompositorPrivate &dptr,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_ZN18QWaylandCompositorC1ER25QWaylandCompositorPrivateP7QObject(
    QWaylandCompositorPrivate *dptr,
    QObject *parent) {
  return new CuteQWaylandCompositor(*dptr, parent);
}

//  a Python function taken by a CuteQWaylandCompositor, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandCompositor(
    QWaylandCompositor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandCompositor *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandCompositor, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandCompositor() {
  return &QWaylandCompositor::staticMetaObject;
}

//  void QWaylandCompositor::create()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QWaylandCompositor6createEv(QWaylandCompositor *self) {
  self->QWaylandCompositor::create();
}

//  void QWaylandCompositor::grabSurface(QWaylandSurfaceGrabber *grabber,
//      const QWaylandBufferRef &buffer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QWaylandCompositor11grabSurfaceEP22QWaylandSurfaceGrabberRK17QWaylandBufferRef(
    QWaylandCompositor *self,
    QWaylandSurfaceGrabber *grabber,
    const QWaylandBufferRef *buffer) {
  self->QWaylandCompositor::grabSurface(grabber, *buffer);
}

//  void QWaylandCompositor::retainedSelectionReceived(QMimeData *mimeData)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QWaylandCompositor25retainedSelectionReceivedEP9QMimeData(
    QWaylandCompositor *self,
    QMimeData *mimeData) {
  static_cast<OwnQWaylandCompositor *>(self)->OwnQWaylandCompositor::retainedSelectionReceived(
      mimeData);
}

//  QWaylandSeat *QWaylandCompositor::createSeat()
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_own_ZN18QWaylandCompositor10createSeatEv(
    QWaylandCompositor *self) {
  return static_cast<OwnQWaylandCompositor *>(self)->OwnQWaylandCompositor::createSeat();
}

//  QWaylandPointer *QWaylandCompositor::createPointerDevice(QWaylandSeat
//      *seat)
extern "C" Q_DECL_EXPORT
QWaylandPointer *ritual_own_ZN18QWaylandCompositor19createPointerDeviceEP12QWaylandSeat(
    QWaylandCompositor *self,
    QWaylandSeat *seat) {
  return static_cast<OwnQWaylandCompositor *>(self)->OwnQWaylandCompositor::createPointerDevice(
      seat);
}

//  QWaylandKeyboard *QWaylandCompositor::createKeyboardDevice(QWaylandSeat
//      *seat)
extern "C" Q_DECL_EXPORT
QWaylandKeyboard *ritual_own_ZN18QWaylandCompositor20createKeyboardDeviceEP12QWaylandSeat(
    QWaylandCompositor *self,
    QWaylandSeat *seat) {
  return static_cast<OwnQWaylandCompositor *>(self)->OwnQWaylandCompositor::createKeyboardDevice(
      seat);
}

//  QWaylandTouch *QWaylandCompositor::createTouchDevice(QWaylandSeat *seat)
extern "C" Q_DECL_EXPORT
QWaylandTouch *ritual_own_ZN18QWaylandCompositor17createTouchDeviceEP12QWaylandSeat(
    QWaylandCompositor *self,
    QWaylandSeat *seat) {
  return static_cast<OwnQWaylandCompositor *>(self)->OwnQWaylandCompositor::createTouchDevice(
      seat);
}

//  a QVector<QWaylandCompositor::ShmFormat> a ritual of QWaylandCompositor
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandCompositor__QVector_QWaylandCompositor_ShmFormat(
    QVector<QWaylandCompositor::ShmFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QWaylandCompositor::ShmFormat>::QList()
extern "C" Q_DECL_EXPORT
QList<QWaylandCompositor::ShmFormat> *ritual_list_make_QWaylandCompositor__ShmFormat() {
  return new QList<QWaylandCompositor::ShmFormat>();
}

//  void QList<QWaylandCompositor::ShmFormat>::append(const
//      QWaylandCompositor::ShmFormat &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWaylandCompositor__ShmFormat(
    QList<QWaylandCompositor::ShmFormat> *self,
    QWaylandCompositor::ShmFormat element) {
  self->append(element);
}

//  qsizetype QList<QWaylandCompositor::ShmFormat>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWaylandCompositor__ShmFormat(
    const QList<QWaylandCompositor::ShmFormat> *self) {
  return self->size();
}

//  const QWaylandCompositor::ShmFormat
//      &QList<QWaylandCompositor::ShmFormat>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWaylandCompositor::ShmFormat ritual_list_at_QWaylandCompositor__ShmFormat(
    const QList<QWaylandCompositor::ShmFormat> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWaylandCompositor::ShmFormat>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWaylandCompositor__ShmFormat(
    QList<QWaylandCompositor::ShmFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QWaylandCompositor::ShmFormat>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWaylandCompositor__ShmFormat() {
  return new QMetaType(QMetaType::fromType<QList<QWaylandCompositor::ShmFormat>>());
}

//  the QMetaSequence of QList<QWaylandCompositor::ShmFormat>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWaylandCompositor__ShmFormat() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWaylandCompositor::ShmFormat>>());
}
