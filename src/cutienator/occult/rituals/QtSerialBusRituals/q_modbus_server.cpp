//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qmodbusserver.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qmodbusserver.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtSerialBus/qmodbusdataunit.h>
#include <QtSerialBus/qmodbuspdu.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QModbusServer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQModbusServer : QModbusServer {
  using QModbusServer::writeData;
  using QModbusServer::readData;
  using QModbusServer::processRequest;
  using QModbusServer::processPrivateRequest;
};

//  A QModbusServer that Python can take functions over in. Every QModbusServer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQModbusServerCall0)(const void *, const QModbusDataUnitMap *, int *);
typedef bool (*CuteQModbusServerCall1)(const void *, int *);
typedef const QVariant * (*CuteQModbusServerCall2)(const void *, int, int *);
typedef bool (*CuteQModbusServerCall3)(const void *, int, const QVariant *, int *);
typedef bool (*CuteQModbusServerCall4)(const void *, const QModbusDataUnit *, int *);
typedef bool (*CuteQModbusServerCall5)(const void *, QModbusDataUnit *, int *);
typedef const QModbusResponse * (*CuteQModbusServerCall6)(const void *, const QModbusPdu *, int *);
typedef const QModbusResponse * (*CuteQModbusServerCall7)(const void *, const QModbusPdu *, int *);
typedef bool (*CuteQModbusServerCall8)(const void *, int *);
typedef void (*CuteQModbusServerCall9)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQModbusServerCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQModbusServerCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQModbusServerCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQModbusServerCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQModbusServerCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQModbusServerCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQModbusServerCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQModbusServer : public QModbusServer {
public:
  using QModbusServer::QModbusServer;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QModbusServer6setMapERK4QMapIN15QModbusDataUnit12RegisterTypeES1_E")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QModbusServer18processesBroadcastEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QModbusServer5valueEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QModbusServer8setValueEiRK8QVariant")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QModbusServer9writeDataERK15QModbusDataUnit")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QModbusServer8readDataEP15QModbusDataUnit")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QModbusServer14processRequestERK10QModbusPdu")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QModbusServer21processPrivateRequestERK10QModbusPdu")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QModbusDevice4openEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QModbusDevice5closeEv")) {
      taken[9] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QModbusServer::setMap(const QModbusDataUnitMap &map)
  bool setMap(const QModbusDataUnitMap &map) override {
    if (taken[0]) {
      int handled = 0;
      CuteQModbusServerCall0 call = reinterpret_cast<CuteQModbusServerCall0>(taken[0]);
      bool given = call(this, &map, &handled);
      if (handled) return given;
    }
    return QModbusServer::setMap(map);
  }

  //  bool QModbusServer::processesBroadcast() const
  bool processesBroadcast() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQModbusServerCall1 call = reinterpret_cast<CuteQModbusServerCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QModbusServer::processesBroadcast();
  }

  //  QVariant QModbusServer::value(int option) const
  QVariant value(int option) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQModbusServerCall2 call = reinterpret_cast<CuteQModbusServerCall2>(taken[2]);
      const QVariant * given = call(this, option, &handled);
      if (handled && given) return *given;
    }
    return QModbusServer::value(option);
  }

  //  bool QModbusServer::setValue(int option, const QVariant &value)
  bool setValue(int option, const QVariant &value) override {
    if (taken[3]) {
      int handled = 0;
      CuteQModbusServerCall3 call = reinterpret_cast<CuteQModbusServerCall3>(taken[3]);
      bool given = call(this, option, &value, &handled);
      if (handled) return given;
    }
    return QModbusServer::setValue(option, value);
  }

  //  bool QModbusServer::writeData(const QModbusDataUnit &unit)
  bool writeData(const QModbusDataUnit &unit) override {
    if (taken[4]) {
      int handled = 0;
      CuteQModbusServerCall4 call = reinterpret_cast<CuteQModbusServerCall4>(taken[4]);
      bool given = call(this, &unit, &handled);
      if (handled) return given;
    }
    return QModbusServer::writeData(unit);
  }

  //  bool QModbusServer::readData(QModbusDataUnit *newData) const
  bool readData(QModbusDataUnit *newData) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQModbusServerCall5 call = reinterpret_cast<CuteQModbusServerCall5>(taken[5]);
      bool given = call(this, newData, &handled);
      if (handled) return given;
    }
    return QModbusServer::readData(newData);
  }

  //  QModbusResponse QModbusServer::processRequest(const QModbusPdu
  //      &request)
  QModbusResponse processRequest(const QModbusPdu &request) override {
    if (taken[6]) {
      int handled = 0;
      CuteQModbusServerCall6 call = reinterpret_cast<CuteQModbusServerCall6>(taken[6]);
      const QModbusResponse * given = call(this, &request, &handled);
      if (handled && given) return *given;
    }
    return QModbusServer::processRequest(request);
  }

  //  QModbusResponse QModbusServer::processPrivateRequest(const QModbusPdu
  //      &request)
  QModbusResponse processPrivateRequest(const QModbusPdu &request) override {
    if (taken[7]) {
      int handled = 0;
      CuteQModbusServerCall7 call = reinterpret_cast<CuteQModbusServerCall7>(taken[7]);
      const QModbusResponse * given = call(this, &request, &handled);
      if (handled && given) return *given;
    }
    return QModbusServer::processPrivateRequest(request);
  }

  //  bool QModbusDevice::open()
  bool open() override {
    if (taken[8]) {
      int handled = 0;
      CuteQModbusServerCall8 call = reinterpret_cast<CuteQModbusServerCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return bool();
  }

  //  void QModbusDevice::close()
  void close() override {
    if (taken[9]) {
      int handled = 0;
      CuteQModbusServerCall9 call = reinterpret_cast<CuteQModbusServerCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQModbusServerCall10 call = reinterpret_cast<CuteQModbusServerCall10>(taken[10]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQModbusServerCall11 call = reinterpret_cast<CuteQModbusServerCall11>(taken[11]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQModbusServerCall12 call = reinterpret_cast<CuteQModbusServerCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQModbusServerCall13 call = reinterpret_cast<CuteQModbusServerCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQModbusServerCall14 call = reinterpret_cast<CuteQModbusServerCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int handled = 0;
      CuteQModbusServerCall15 call = reinterpret_cast<CuteQModbusServerCall15>(taken[15]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int handled = 0;
      CuteQModbusServerCall16 call = reinterpret_cast<CuteQModbusServerCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QModbusServer::metaObject();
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
    return QModbusServer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QModbusServer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QModbusServer10metaObjectEv(
    const QModbusServer *self) {
  return self->metaObject();
}

//  void *QModbusServer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QModbusServer11qt_metacastEPKc(
    QModbusServer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QModbusServer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QModbusServer11qt_metacallEN11QMetaObject4CallEiPPv(
    QModbusServer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QModbusServer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QModbusServer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QModbusServer::tr(s, c, n));
}

//  QModbusServerPrivate *QModbusServer::d_func()
extern "C" Q_DECL_EXPORT
QModbusServerPrivate *ritual_ZN13QModbusServer6d_funcEv(
    QModbusServer *self) {
  return self->d_func();
}

//  const QModbusServerPrivate *QModbusServer::d_func() const
extern "C" Q_DECL_EXPORT
const QModbusServerPrivate *ritual_ZNK13QModbusServer6d_funcEv(
    const QModbusServer *self) {
  return self->d_func();
}

//  QModbusServer::QModbusServer(QObject *parent)
extern "C" Q_DECL_EXPORT
QModbusServer *ritual_ZN13QModbusServerC1EP7QObject(QObject *parent) {
  return new CuteQModbusServer(parent);
}

//  QModbusServer::~QModbusServer()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QModbusServerD1Ev(QModbusServer *self) {
  delete self;
}

//  int QModbusServer::serverAddress() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QModbusServer13serverAddressEv(const QModbusServer *self) {
  return self->serverAddress();
}

//  void QModbusServer::setServerAddress(int serverAddress)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QModbusServer16setServerAddressEi(
    QModbusServer *self,
    int serverAddress) {
  self->setServerAddress(serverAddress);
}

//  bool QModbusServer::setMap(const QModbusDataUnitMap &map)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QModbusServer6setMapERK4QMapIN15QModbusDataUnit12RegisterTypeES1_E(
    QModbusServer *self,
    const QModbusDataUnitMap *map) {
  return self->setMap(*map);
}

//  bool QModbusServer::processesBroadcast() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QModbusServer18processesBroadcastEv(
    const QModbusServer *self) {
  return self->processesBroadcast();
}

//  QVariant QModbusServer::value(int option) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QModbusServer5valueEi(
    const QModbusServer *self,
    int option) {
  return new QVariant(self->value(option));
}

//  bool QModbusServer::setValue(int option, const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QModbusServer8setValueEiRK8QVariant(
    QModbusServer *self,
    int option,
    const QVariant *value) {
  return self->setValue(option, *value);
}

//  bool QModbusServer::data(QModbusDataUnit *newData) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QModbusServer4dataEP15QModbusDataUnit(
    const QModbusServer *self,
    QModbusDataUnit *newData) {
  return self->data(newData);
}

//  bool QModbusServer::setData(const QModbusDataUnit &unit)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QModbusServer7setDataERK15QModbusDataUnit(
    QModbusServer *self,
    const QModbusDataUnit *unit) {
  return self->setData(*unit);
}

//  bool QModbusServer::setData(QModbusDataUnit::RegisterType table, quint16
//      address, quint16 data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QModbusServer7setDataEN15QModbusDataUnit12RegisterTypeEtt(
    QModbusServer *self,
    QModbusDataUnit::RegisterType table,
    quint16 address,
    quint16 data) {
  return self->setData(table, address, data);
}

//  bool QModbusServer::data(QModbusDataUnit::RegisterType table, quint16
//      address, quint16 *data) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QModbusServer4dataEN15QModbusDataUnit12RegisterTypeEtPt(
    const QModbusServer *self,
    QModbusDataUnit::RegisterType table,
    quint16 address,
    quint16 *data) {
  return self->data(table, address, data);
}

//  void QModbusServer::dataWritten(QModbusDataUnit::RegisterType table, int
//      address, int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QModbusServer11dataWrittenEN15QModbusDataUnit12RegisterTypeEii(
    QModbusServer *self,
    QModbusDataUnit::RegisterType table,
    int address,
    int size) {
  self->dataWritten(table, address, size);
}

//  QModbusServer::QModbusServer(QModbusServerPrivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QModbusServer *ritual_ZN13QModbusServerC1ER20QModbusServerPrivateP7QObject(
    QModbusServerPrivate *dd,
    QObject *parent) {
  return new CuteQModbusServer(*dd, parent);
}

//  bool QModbusServer::writeData(const QModbusDataUnit &unit)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QModbusServer9writeDataERK15QModbusDataUnit(
    QModbusServer *self,
    const QModbusDataUnit *unit) {
  return self->writeData(*unit);
}

//  bool QModbusServer::readData(QModbusDataUnit *newData) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QModbusServer8readDataEP15QModbusDataUnit(
    const QModbusServer *self,
    QModbusDataUnit *newData) {
  return self->readData(newData);
}

//  QModbusResponse QModbusServer::processRequest(const QModbusPdu &request)
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_ZN13QModbusServer14processRequestERK10QModbusPdu(
    QModbusServer *self,
    const QModbusPdu *request) {
  return new QModbusResponse(self->processRequest(*request));
}

//  QModbusResponse QModbusServer::processPrivateRequest(const QModbusPdu
//      &request)
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_ZN13QModbusServer21processPrivateRequestERK10QModbusPdu(
    QModbusServer *self,
    const QModbusPdu *request) {
  return new QModbusResponse(self->processPrivateRequest(*request));
}

//  a Python function taken by a CuteQModbusServer, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QModbusServer(
    QModbusServer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQModbusServer *>(self)->take(key, call);
}

//  the method list moc wrote for QModbusServer, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QModbusServer() {
  return &QModbusServer::staticMetaObject;
}

//  bool QModbusServer::processesBroadcast() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QModbusServer18processesBroadcastEv(
    const QModbusServer *self) {
  return self->QModbusServer::processesBroadcast();
}

//  QVariant QModbusServer::value(int option) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK13QModbusServer5valueEi(
    const QModbusServer *self,
    int option) {
  return new QVariant(self->QModbusServer::value(option));
}

//  bool QModbusServer::setValue(int option, const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QModbusServer8setValueEiRK8QVariant(
    QModbusServer *self,
    int option,
    const QVariant *value) {
  return self->QModbusServer::setValue(option, *value);
}

//  bool QModbusServer::writeData(const QModbusDataUnit &unit)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QModbusServer9writeDataERK15QModbusDataUnit(
    QModbusServer *self,
    const QModbusDataUnit *unit) {
  return static_cast<OwnQModbusServer *>(self)->OwnQModbusServer::writeData(
      *unit);
}

//  bool QModbusServer::readData(QModbusDataUnit *newData) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QModbusServer8readDataEP15QModbusDataUnit(
    const QModbusServer *self,
    QModbusDataUnit *newData) {
  return static_cast<const OwnQModbusServer *>(self)->OwnQModbusServer::readData(
      newData);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

//  QModbusResponse QModbusServer::processRequest(const QModbusPdu &request)
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_own_ZN13QModbusServer14processRequestERK10QModbusPdu(
    QModbusServer *self,
    const QModbusPdu *request) {
  return new QModbusResponse(
      static_cast<OwnQModbusServer *>(self)->OwnQModbusServer::processRequest(
          *request));
}

//  QModbusResponse QModbusServer::processPrivateRequest(const QModbusPdu
//      &request)
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_own_ZN13QModbusServer21processPrivateRequestERK10QModbusPdu(
    QModbusServer *self,
    const QModbusPdu *request) {
  return new QModbusResponse(
      static_cast<OwnQModbusServer *>(self)->OwnQModbusServer::processPrivateRequest(
          *request));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QModbusServer::setMap(const QModbusDataUnitMap &map)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QModbusServer6setMapERK4QMapIN15QModbusDataUnit12RegisterTypeES1_E(
    QModbusServer *self,
    const QModbusDataUnitMap *map) {
  return self->QModbusServer::setMap(*map);
}
