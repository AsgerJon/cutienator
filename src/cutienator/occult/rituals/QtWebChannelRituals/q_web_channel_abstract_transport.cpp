//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannel/qwebchannelabstracttransport.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtWebChannel/qwebchannelabstracttransport.h>
#include <QtCore/qstring.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWebChannelAbstractTransport that Python can take functions over in. Every QWebChannelAbstractTransport
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWebChannelAbstractTransportCall0)(const void *, const QJsonObject *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWebChannelAbstractTransportCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWebChannelAbstractTransportCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebChannelAbstractTransportCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebChannelAbstractTransportCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebChannelAbstractTransportCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebChannelAbstractTransportCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWebChannelAbstractTransportCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWebChannelAbstractTransport : public QWebChannelAbstractTransport {
public:
  using QWebChannelAbstractTransport::QWebChannelAbstractTransport;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN28QWebChannelAbstractTransport11sendMessageERK11QJsonObject")) {
      taken[0] = call;
      return true;
    }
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

  //  void QWebChannelAbstractTransport::sendMessage(const QJsonObject
  //      &message)
  void sendMessage(const QJsonObject &message) override {
    if (taken[0]) {
      int handled = 0;
      CuteQWebChannelAbstractTransportCall0 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall0>(taken[0]);
      call(this, &message, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQWebChannelAbstractTransportCall1 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall1>(taken[1]);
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
      CuteQWebChannelAbstractTransportCall2 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall2>(taken[2]);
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
      CuteQWebChannelAbstractTransportCall3 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall3>(taken[3]);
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
      CuteQWebChannelAbstractTransportCall4 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall4>(taken[4]);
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
      CuteQWebChannelAbstractTransportCall5 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall5>(taken[5]);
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
      CuteQWebChannelAbstractTransportCall6 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall6>(taken[6]);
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
      CuteQWebChannelAbstractTransportCall7 call = reinterpret_cast<CuteQWebChannelAbstractTransportCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QWebChannelAbstractTransport::metaObject();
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
    return QWebChannelAbstractTransport::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWebChannelAbstractTransport::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QWebChannelAbstractTransport10metaObjectEv(
    const QWebChannelAbstractTransport *self) {
  return self->metaObject();
}

//  void *QWebChannelAbstractTransport::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QWebChannelAbstractTransport11qt_metacastEPKc(
    QWebChannelAbstractTransport *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWebChannelAbstractTransport::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QWebChannelAbstractTransport11qt_metacallEN11QMetaObject4CallEiPPv(
    QWebChannelAbstractTransport *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWebChannelAbstractTransport::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QWebChannelAbstractTransport2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWebChannelAbstractTransport::tr(s, c, n));
}

//  QWebChannelAbstractTransport::QWebChannelAbstractTransport(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QWebChannelAbstractTransport *ritual_ZN28QWebChannelAbstractTransportC1EP7QObject(
    QObject *parent) {
  return new CuteQWebChannelAbstractTransport(parent);
}

//  QWebChannelAbstractTransport::~QWebChannelAbstractTransport()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebChannelAbstractTransportD1Ev(
    QWebChannelAbstractTransport *self) {
  delete self;
}

//  void QWebChannelAbstractTransport::sendMessage(const QJsonObject
//      &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebChannelAbstractTransport11sendMessageERK11QJsonObject(
    QWebChannelAbstractTransport *self,
    const QJsonObject *message) {
  self->sendMessage(*message);
}

//  void QWebChannelAbstractTransport::messageReceived(const QJsonObject
//      &message, QWebChannelAbstractTransport *transport)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebChannelAbstractTransport15messageReceivedERK11QJsonObjectPS_(
    QWebChannelAbstractTransport *self,
    const QJsonObject *message,
    QWebChannelAbstractTransport *transport) {
  self->messageReceived(*message, transport);
}

//  a Python function taken by a CuteQWebChannelAbstractTransport, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWebChannelAbstractTransport(
    QWebChannelAbstractTransport *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWebChannelAbstractTransport *>(self)->take(key, call);
}

//  the method list moc wrote for QWebChannelAbstractTransport, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebChannelAbstractTransport() {
  return &QWebChannelAbstractTransport::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QWebChannelAbstractTransport *>::QList()
extern "C" Q_DECL_EXPORT
QList<QWebChannelAbstractTransport *> *ritual_list_make_QWebChannelAbstractTransport_ptr() {
  return new QList<QWebChannelAbstractTransport *>();
}

//  void QList<QWebChannelAbstractTransport *>::append(const
//      QWebChannelAbstractTransport * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWebChannelAbstractTransport_ptr(
    QList<QWebChannelAbstractTransport *> *self,
    QWebChannelAbstractTransport *element) {
  self->append(element);
}

//  qsizetype QList<QWebChannelAbstractTransport *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWebChannelAbstractTransport_ptr(
    const QList<QWebChannelAbstractTransport *> *self) {
  return self->size();
}

//  const QWebChannelAbstractTransport * &QList<QWebChannelAbstractTransport
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWebChannelAbstractTransport *ritual_list_at_QWebChannelAbstractTransport_ptr(
    const QList<QWebChannelAbstractTransport *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWebChannelAbstractTransport *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWebChannelAbstractTransport_ptr(
    QList<QWebChannelAbstractTransport *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QMultiHash<QWebChannelAbstractTransport *, QString>:
//      QMultiHash<QWebChannelAbstractTransport *, QString>()
extern "C" Q_DECL_EXPORT
QMultiHash<QWebChannelAbstractTransport *, QString> *ritual_map_make_QMultiHash_QWebChannelAbstractTransport_ptr_QString() {
  return new QMultiHash<QWebChannelAbstractTransport *, QString>();
}

//  QMultiHash<QWebChannelAbstractTransport *, QString>: insert(const Key
//      &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_QWebChannelAbstractTransport_ptr_QString(
    QMultiHash<QWebChannelAbstractTransport *, QString> *self,
    QWebChannelAbstractTransport *key,
    const QString *value) {
  self->insert(key, *value);
}

//  QMultiHash<QWebChannelAbstractTransport *, QString>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_QWebChannelAbstractTransport_ptr_QString(
    const QMultiHash<QWebChannelAbstractTransport *, QString> *self) {
  return self->size();
}

//  QMultiHash<QWebChannelAbstractTransport *, QString>: the key at a place
extern "C" Q_DECL_EXPORT
QWebChannelAbstractTransport *ritual_map_key_QMultiHash_QWebChannelAbstractTransport_ptr_QString(
    const QMultiHash<QWebChannelAbstractTransport *, QString> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMultiHash<QWebChannelAbstractTransport *, QString>: the value at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_value_QMultiHash_QWebChannelAbstractTransport_ptr_QString(
    const QMultiHash<QWebChannelAbstractTransport *, QString> *self,
    long long index) {
  return new QString(*std::next(self->constBegin(), index));
}

//  QMultiHash<QWebChannelAbstractTransport *, QString>: contains(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_QWebChannelAbstractTransport_ptr_QString(
    const QMultiHash<QWebChannelAbstractTransport *, QString> *self,
    QWebChannelAbstractTransport *key) {
  return self->contains(key);
}

//  QMultiHash<QWebChannelAbstractTransport *, QString>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_map_get_QMultiHash_QWebChannelAbstractTransport_ptr_QString(
    const QMultiHash<QWebChannelAbstractTransport *, QString> *self,
    QWebChannelAbstractTransport *key) {
  return new QString(self->value(key));
}

//  QMultiHash<QWebChannelAbstractTransport *, QString>: ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_QWebChannelAbstractTransport_ptr_QString(
    QMultiHash<QWebChannelAbstractTransport *, QString> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QWebChannelAbstractTransport *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWebChannelAbstractTransport_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QWebChannelAbstractTransport *>>());
}

//  the QMetaSequence of QList<QWebChannelAbstractTransport *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWebChannelAbstractTransport_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWebChannelAbstractTransport *>>());
}

//  the QMetaType of QMultiHash<QWebChannelAbstractTransport *, QString>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMultiHash_QWebChannelAbstractTransport_ptr_QString() {
  return new QMetaType(QMetaType::fromType<QMultiHash<QWebChannelAbstractTransport *, QString>>());
}

//  the QMetaAssociation of QMultiHash<QWebChannelAbstractTransport *,
//      QString>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMultiHash_QWebChannelAbstractTransport_ptr_QString() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMultiHash<QWebChannelAbstractTransport *, QString>>());
}
