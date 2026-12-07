//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSet>
#include <QtCore/QString>

//  A QtROIoDeviceBase that Python can take functions over in. Every QtROIoDeviceBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQtROIoDeviceBaseCall0)(const void *, const QByteArray *, int *);
typedef void (*CuteQtROIoDeviceBaseCall1)(const void *, const QByteArray *, qint64, int *);
typedef bool (*CuteQtROIoDeviceBaseCall2)(const void *, int *);
typedef void (*CuteQtROIoDeviceBaseCall3)(const void *, int *);
typedef qint64 (*CuteQtROIoDeviceBaseCall4)(const void *, int *);
typedef void * (*CuteQtROIoDeviceBaseCall5)(const void *, int *);
typedef QString * (*CuteQtROIoDeviceBaseCall6)(const void *, int *);
typedef void (*CuteQtROIoDeviceBaseCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtROIoDeviceBaseCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtROIoDeviceBaseCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROIoDeviceBaseCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROIoDeviceBaseCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROIoDeviceBaseCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROIoDeviceBaseCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtROIoDeviceBaseCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtROIoDeviceBase : public QtROIoDeviceBase {
public:
  using QtROIoDeviceBase::QtROIoDeviceBase;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase5writeERK10QByteArray")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase5writeERK10QByteArrayx")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase6isOpenEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase5closeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase14bytesAvailableEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase10connectionEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QtROIoDeviceBase10deviceTypeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QtROIoDeviceBase7doCloseEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QtROIoDeviceBase::write(const QByteArray &data)
  void write(const QByteArray &data) override {
    if (taken[0]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall0 call = reinterpret_cast<CuteQtROIoDeviceBaseCall0>(taken[0]);
      call(this, &data, &handled);
      if (handled) return;
    }
    QtROIoDeviceBase::write(data);
  }

  //  void QtROIoDeviceBase::write(const QByteArray &data, qint64 a1)
  void write(const QByteArray &data, qint64 a1) override {
    if (taken[1]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall1 call = reinterpret_cast<CuteQtROIoDeviceBaseCall1>(taken[1]);
      call(this, &data, a1, &handled);
      if (handled) return;
    }
    QtROIoDeviceBase::write(data, a1);
  }

  //  bool QtROIoDeviceBase::isOpen() const
  bool isOpen() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall2 call = reinterpret_cast<CuteQtROIoDeviceBaseCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QtROIoDeviceBase::isOpen();
  }

  //  void QtROIoDeviceBase::close()
  void close() override {
    if (taken[3]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall3 call = reinterpret_cast<CuteQtROIoDeviceBaseCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QtROIoDeviceBase::close();
  }

  //  qint64 QtROIoDeviceBase::bytesAvailable() const
  qint64 bytesAvailable() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall4 call = reinterpret_cast<CuteQtROIoDeviceBaseCall4>(taken[4]);
      qint64 given = call(this, &handled);
      if (handled) return given;
    }
    return QtROIoDeviceBase::bytesAvailable();
  }

  //  QIODevice *QtROIoDeviceBase::connection() const
  QIODevice *connection() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall5 call = reinterpret_cast<CuteQtROIoDeviceBaseCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QIODevice *>(given);
    }
    return {};
  }

  //  QString QtROIoDeviceBase::deviceType() const
  QString deviceType() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall6 call = reinterpret_cast<CuteQtROIoDeviceBaseCall6>(taken[6]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }

  //  void QtROIoDeviceBase::doClose()
  void doClose() override {
    if (taken[7]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall7 call = reinterpret_cast<CuteQtROIoDeviceBaseCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall8 call = reinterpret_cast<CuteQtROIoDeviceBaseCall8>(taken[8]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall9 call = reinterpret_cast<CuteQtROIoDeviceBaseCall9>(taken[9]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall10 call = reinterpret_cast<CuteQtROIoDeviceBaseCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall11 call = reinterpret_cast<CuteQtROIoDeviceBaseCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall12 call = reinterpret_cast<CuteQtROIoDeviceBaseCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall13 call = reinterpret_cast<CuteQtROIoDeviceBaseCall13>(taken[13]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int handled = 0;
      CuteQtROIoDeviceBaseCall14 call = reinterpret_cast<CuteQtROIoDeviceBaseCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : QtROIoDeviceBase::metaObject();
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
    return QtROIoDeviceBase::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtROIoDeviceBase::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QtROIoDeviceBase10metaObjectEv(
    const QtROIoDeviceBase *self) {
  return self->metaObject();
}

//  void *QtROIoDeviceBase::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QtROIoDeviceBase11qt_metacastEPKc(
    QtROIoDeviceBase *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtROIoDeviceBase::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QtROIoDeviceBase11qt_metacallEN11QMetaObject4CallEiPPv(
    QtROIoDeviceBase *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QtROIoDeviceBase::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QtROIoDeviceBase2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtROIoDeviceBase::tr(s, c, n));
}

//  QtROIoDeviceBase::QtROIoDeviceBase(QObject *parent)
extern "C" Q_DECL_EXPORT
QtROIoDeviceBase *ritual_ZN16QtROIoDeviceBaseC1EP7QObject(QObject *parent) {
  return new CuteQtROIoDeviceBase(parent);
}

//  QtROIoDeviceBase::~QtROIoDeviceBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBaseD1Ev(QtROIoDeviceBase *self) {
  delete self;
}

//  bool QtROIoDeviceBase::read(QtRemoteObjects::QRemoteObjectPacketTypeEnum
//      &a0, QString &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QtROIoDeviceBase4readERN15QtRemoteObjects27QRemoteObjectPacketTypeEnumER7QString(
    QtROIoDeviceBase *self,
    QtRemoteObjects::QRemoteObjectPacketTypeEnum *a0,
    QString *a1) {
  return self->read(*a0, *a1);
}

//  void QtROIoDeviceBase::write(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase5writeERK10QByteArray(
    QtROIoDeviceBase *self,
    const QByteArray *data) {
  self->write(*data);
}

//  void QtROIoDeviceBase::write(const QByteArray &data, qint64 a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase5writeERK10QByteArrayx(
    QtROIoDeviceBase *self,
    const QByteArray *data,
    qint64 a1) {
  self->write(*data, a1);
}

//  bool QtROIoDeviceBase::isOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QtROIoDeviceBase6isOpenEv(const QtROIoDeviceBase *self) {
  return self->isOpen();
}

//  void QtROIoDeviceBase::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase5closeEv(QtROIoDeviceBase *self) {
  self->close();
}

//  qint64 QtROIoDeviceBase::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK16QtROIoDeviceBase14bytesAvailableEv(
    const QtROIoDeviceBase *self) {
  return self->bytesAvailable();
}

//  QIODevice *QtROIoDeviceBase::connection() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK16QtROIoDeviceBase10connectionEv(
    const QtROIoDeviceBase *self) {
  return self->connection();
}

//  void QtROIoDeviceBase::initializeDataStream()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase20initializeDataStreamEv(
    QtROIoDeviceBase *self) {
  self->initializeDataStream();
}

//  bool QtROIoDeviceBase::isClosing() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QtROIoDeviceBase9isClosingEv(const QtROIoDeviceBase *self) {
  return self->isClosing();
}

//  void QtROIoDeviceBase::addSource(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase9addSourceERK7QString(
    QtROIoDeviceBase *self,
    const QString *a0) {
  self->addSource(*a0);
}

//  void QtROIoDeviceBase::removeSource(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase12removeSourceERK7QString(
    QtROIoDeviceBase *self,
    const QString *a0) {
  self->removeSource(*a0);
}

//  QSet<QString> QtROIoDeviceBase::remoteObjects() const
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_ZNK16QtROIoDeviceBase13remoteObjectsEv(
    const QtROIoDeviceBase *self) {
  return new QSet<QString>(self->remoteObjects());
}

//  void QtROIoDeviceBase::readyRead()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase9readyReadEv(QtROIoDeviceBase *self) {
  self->readyRead();
}

//  void QtROIoDeviceBase::disconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase12disconnectedEv(QtROIoDeviceBase *self) {
  self->disconnected();
}

//  QtROIoDeviceBase::QtROIoDeviceBase(QtROIoDeviceBasePrivate &a0, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QtROIoDeviceBase *ritual_ZN16QtROIoDeviceBaseC1ER23QtROIoDeviceBasePrivateP7QObject(
    QtROIoDeviceBasePrivate *a0,
    QObject *parent) {
  return new CuteQtROIoDeviceBase(*a0, parent);
}

//  QString QtROIoDeviceBase::deviceType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QtROIoDeviceBase10deviceTypeEv(
    const QtROIoDeviceBase *self) {
  return new QString(self->deviceType());
}

//  void QtROIoDeviceBase::doClose()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QtROIoDeviceBase7doCloseEv(QtROIoDeviceBase *self) {
  self->doClose();
}

//  QtROIoDeviceBasePrivate *QtROIoDeviceBase::d_func()
extern "C" Q_DECL_EXPORT
QtROIoDeviceBasePrivate *ritual_ZN16QtROIoDeviceBase6d_funcEv(
    QtROIoDeviceBase *self) {
  return self->d_func();
}

//  const QtROIoDeviceBasePrivate *QtROIoDeviceBase::d_func() const
extern "C" Q_DECL_EXPORT
const QtROIoDeviceBasePrivate *ritual_ZNK16QtROIoDeviceBase6d_funcEv(
    const QtROIoDeviceBase *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQtROIoDeviceBase, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtROIoDeviceBase(
    QtROIoDeviceBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtROIoDeviceBase *>(self)->take(key, call);
}

//  the method list moc wrote for QtROIoDeviceBase, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtROIoDeviceBase() {
  return &QtROIoDeviceBase::staticMetaObject;
}

//  void QtROIoDeviceBase::write(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QtROIoDeviceBase5writeERK10QByteArray(
    QtROIoDeviceBase *self,
    const QByteArray *data) {
  self->QtROIoDeviceBase::write(*data);
}

//  void QtROIoDeviceBase::write(const QByteArray &data, qint64 a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QtROIoDeviceBase5writeERK10QByteArrayx(
    QtROIoDeviceBase *self,
    const QByteArray *data,
    qint64 a1) {
  self->QtROIoDeviceBase::write(*data, a1);
}

//  bool QtROIoDeviceBase::isOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QtROIoDeviceBase6isOpenEv(
    const QtROIoDeviceBase *self) {
  return self->QtROIoDeviceBase::isOpen();
}

//  void QtROIoDeviceBase::close()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QtROIoDeviceBase5closeEv(QtROIoDeviceBase *self) {
  self->QtROIoDeviceBase::close();
}

//  qint64 QtROIoDeviceBase::bytesAvailable() const
extern "C" Q_DECL_EXPORT
qint64 ritual_own_ZNK16QtROIoDeviceBase14bytesAvailableEv(
    const QtROIoDeviceBase *self) {
  return self->QtROIoDeviceBase::bytesAvailable();
}

//  a QSet<QString> a ritual of QtROIoDeviceBase gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QtROIoDeviceBase__QSet_QString(QSet<QString> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QtROIoDeviceBase *>::QList()
extern "C" Q_DECL_EXPORT
QList<QtROIoDeviceBase *> *ritual_list_make_QtROIoDeviceBase_ptr() {
  return new QList<QtROIoDeviceBase *>();
}

//  void QList<QtROIoDeviceBase *>::append(const QtROIoDeviceBase * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QtROIoDeviceBase_ptr(
    QList<QtROIoDeviceBase *> *self,
    QtROIoDeviceBase *element) {
  self->append(element);
}

//  qsizetype QList<QtROIoDeviceBase *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QtROIoDeviceBase_ptr(
    const QList<QtROIoDeviceBase *> *self) {
  return self->size();
}

//  const QtROIoDeviceBase * &QList<QtROIoDeviceBase *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QtROIoDeviceBase *ritual_list_at_QtROIoDeviceBase_ptr(
    const QList<QtROIoDeviceBase *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QtROIoDeviceBase *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QtROIoDeviceBase_ptr(QList<QtROIoDeviceBase *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QtROIoDeviceBase *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QtROIoDeviceBase *> *ritual_qset_make_QtROIoDeviceBase_ptr() {
  return new QSet<QtROIoDeviceBase *>();
}

//  void QSet<QtROIoDeviceBase *>::insert(const QtROIoDeviceBase * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QtROIoDeviceBase_ptr(
    QSet<QtROIoDeviceBase *> *self,
    QtROIoDeviceBase *element) {
  self->insert(element);
}

//  qsizetype QSet<QtROIoDeviceBase *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QtROIoDeviceBase_ptr(
    const QSet<QtROIoDeviceBase *> *self) {
  return self->size();
}

//  const QtROIoDeviceBase * &QSet<QtROIoDeviceBase
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QtROIoDeviceBase *ritual_qset_at_QtROIoDeviceBase_ptr(
    const QSet<QtROIoDeviceBase *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QtROIoDeviceBase *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QtROIoDeviceBase_ptr(QSet<QtROIoDeviceBase *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

//  QHash<QtROIoDeviceBase *, QUrl>: QHash<QtROIoDeviceBase *, QUrl>()
extern "C" Q_DECL_EXPORT
QHash<QtROIoDeviceBase *, QUrl> *ritual_map_make_QHash_QtROIoDeviceBase_ptr_QUrl() {
  return new QHash<QtROIoDeviceBase *, QUrl>();
}

//  QHash<QtROIoDeviceBase *, QUrl>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QtROIoDeviceBase_ptr_QUrl(
    QHash<QtROIoDeviceBase *, QUrl> *self,
    QtROIoDeviceBase *key,
    const QUrl *value) {
  self->insert(key, *value);
}

//  QHash<QtROIoDeviceBase *, QUrl>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QtROIoDeviceBase_ptr_QUrl(
    const QHash<QtROIoDeviceBase *, QUrl> *self) {
  return self->size();
}

//  QHash<QtROIoDeviceBase *, QUrl>: the key at a place
extern "C" Q_DECL_EXPORT
QtROIoDeviceBase *ritual_map_key_QHash_QtROIoDeviceBase_ptr_QUrl(
    const QHash<QtROIoDeviceBase *, QUrl> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QtROIoDeviceBase *, QUrl>: the value at a place
extern "C" Q_DECL_EXPORT
QUrl *ritual_map_value_QHash_QtROIoDeviceBase_ptr_QUrl(
    const QHash<QtROIoDeviceBase *, QUrl> *self,
    long long index) {
  return new QUrl(*std::next(self->constBegin(), index));
}

//  QHash<QtROIoDeviceBase *, QUrl>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QtROIoDeviceBase_ptr_QUrl(
    const QHash<QtROIoDeviceBase *, QUrl> *self,
    QtROIoDeviceBase *key) {
  return self->contains(key);
}

//  QHash<QtROIoDeviceBase *, QUrl>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_map_get_QHash_QtROIoDeviceBase_ptr_QUrl(
    const QHash<QtROIoDeviceBase *, QUrl> *self,
    QtROIoDeviceBase *key) {
  return new QUrl(self->value(key));
}

//  QHash<QtROIoDeviceBase *, QUrl>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QtROIoDeviceBase_ptr_QUrl(
    QHash<QtROIoDeviceBase *, QUrl> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSet<QtROIoDeviceBase *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QtROIoDeviceBase_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QtROIoDeviceBase *>>());
}

//  the QMetaSequence of QSet<QtROIoDeviceBase *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QtROIoDeviceBase_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QtROIoDeviceBase *>>());
}

//  the QMetaType of QList<QtROIoDeviceBase *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QtROIoDeviceBase_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QtROIoDeviceBase *>>());
}

//  the QMetaSequence of QList<QtROIoDeviceBase *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QtROIoDeviceBase_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QtROIoDeviceBase *>>());
}

//  the QMetaType of QHash<QtROIoDeviceBase *, QUrl>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QtROIoDeviceBase_ptr_QUrl() {
  return new QMetaType(QMetaType::fromType<QHash<QtROIoDeviceBase *, QUrl>>());
}

//  the QMetaAssociation of QHash<QtROIoDeviceBase *, QUrl>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QtROIoDeviceBase_ptr_QUrl() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QtROIoDeviceBase *, QUrl>>());
}
