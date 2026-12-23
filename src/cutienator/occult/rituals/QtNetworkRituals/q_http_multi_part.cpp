//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhttpmultipart.h, Qt 6.12.0. Changes made here are lost, save
//  what 'append' does after Qt's own, written by hand on 2026-12-23, and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtNetwork/qtnetworkglobal.h>
#if (defined(Q_OS_WASM)) || (QT_CONFIG(http))
#if QT_CONFIG(http)
#include <QtNetwork/qhttpmultipart.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/private/qobject_p.h>
#include <QtNetwork/private/qhttpmultipart_p.h>

//  Gives the device of a part, which Qt keeps to itself: only naming where it
//  is here, where C++ asks for no access, gives it.
namespace {
QIODevice *cuteDeviceOf(const QHttpPart &part);
template <auto Data>
struct CutePartData {
  friend QIODevice *cuteDeviceOf(const QHttpPart &part) {
    return (part.*Data).constData()->bodyDevice;
  }
};
template struct CutePartData<&QHttpPart::d>;
}  // namespace

//  A QHttpMultiPart that Python can take functions over in. Every QHttpMultiPart
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttpMultiPartCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHttpMultiPartCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpMultiPartCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpMultiPartCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpMultiPartCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpMultiPartCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHttpMultiPartCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHttpMultiPart : public QHttpMultiPart {
public:
  using QHttpMultiPart::QHttpMultiPart;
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
      CuteQHttpMultiPartCall0 cuteCall = reinterpret_cast<CuteQHttpMultiPartCall0>(taken[0]);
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
      CuteQHttpMultiPartCall1 cuteCall = reinterpret_cast<CuteQHttpMultiPartCall1>(taken[1]);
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
      CuteQHttpMultiPartCall2 cuteCall = reinterpret_cast<CuteQHttpMultiPartCall2>(taken[2]);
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
      CuteQHttpMultiPartCall3 cuteCall = reinterpret_cast<CuteQHttpMultiPartCall3>(taken[3]);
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
      CuteQHttpMultiPartCall4 cuteCall = reinterpret_cast<CuteQHttpMultiPartCall4>(taken[4]);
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
      CuteQHttpMultiPartCall5 cuteCall = reinterpret_cast<CuteQHttpMultiPartCall5>(taken[5]);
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
      CuteQHttpMultiPartCall6 cuteCall = reinterpret_cast<CuteQHttpMultiPartCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QHttpMultiPart::metaObject();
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
    return QHttpMultiPart::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHttpMultiPart::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QHttpMultiPart10metaObjectEv(
    const QHttpMultiPart *self) {
  return self->metaObject();
}

//  void *QHttpMultiPart::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QHttpMultiPart11qt_metacastEPKc(
    QHttpMultiPart *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHttpMultiPart::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QHttpMultiPart11qt_metacallEN11QMetaObject4CallEiPPv(
    QHttpMultiPart *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHttpMultiPart::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QHttpMultiPart2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHttpMultiPart::tr(s, c, n));
}

//  QHttpMultiPart::QHttpMultiPart(QObject *parent)
extern "C" Q_DECL_EXPORT
QHttpMultiPart *ritual_ZN14QHttpMultiPartC1EP7QObject(QObject *parent) {
  return new CuteQHttpMultiPart(parent);
}

//  QHttpMultiPart::QHttpMultiPart(ContentType contentType, QObject *parent)
extern "C" Q_DECL_EXPORT
QHttpMultiPart *ritual_ZN14QHttpMultiPartC1ENS_11ContentTypeEP7QObject(
    QHttpMultiPart::ContentType contentType,
    QObject *parent) {
  return new CuteQHttpMultiPart(contentType, parent);
}

//  QHttpMultiPart::~QHttpMultiPart()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QHttpMultiPartD1Ev(QHttpMultiPart *self) {
  delete self;
}

//  void QHttpMultiPart::append(const QHttpPart &httpPart)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QHttpMultiPart6appendERK9QHttpPart(
    QHttpMultiPart *self,
    const QHttpPart *httpPart) {
  self->append(*httpPart);
  //  By hand on 2026-12-23 (the ledger's P251): Qt reads the part through the
  //  address of its device, also where that is gone. It is empty then.
  if (QIODevice *const device = cuteDeviceOf(*httpPart))
    QObject::connect(
        device, &QObject::destroyed, self,
        [self, device] {
          auto *const own =
              static_cast<QHttpMultiPartPrivate *>(QObjectPrivate::get(self));
          for (QHttpPart &part : own->parts)
            if (cuteDeviceOf(part) == device)
              part.setBodyDevice(nullptr);
        },
        Qt::DirectConnection);
}

//  void QHttpMultiPart::setContentType(ContentType contentType)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QHttpMultiPart14setContentTypeENS_11ContentTypeE(
    QHttpMultiPart *self,
    QHttpMultiPart::ContentType contentType) {
  self->setContentType(contentType);
}

//  QByteArray QHttpMultiPart::boundary() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK14QHttpMultiPart8boundaryEv(
    const QHttpMultiPart *self) {
  return new QByteArray(self->boundary());
}

//  void QHttpMultiPart::setBoundary(const QByteArray &boundary)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QHttpMultiPart11setBoundaryERK10QByteArray(
    QHttpMultiPart *self,
    const QByteArray *boundary) {
  self->setBoundary(*boundary);
}

//  a Python function taken by a CuteQHttpMultiPart, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHttpMultiPart(
    QHttpMultiPart *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHttpMultiPart *>(self)->take(key, call);
}

//  the method list moc wrote for QHttpMultiPart, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHttpMultiPart() {
  return &QHttpMultiPart::staticMetaObject;
}

#endif  // QT_CONFIG(http)
#endif  // (defined(Q_OS_WASM)) || (QT_CONFIG(http))
