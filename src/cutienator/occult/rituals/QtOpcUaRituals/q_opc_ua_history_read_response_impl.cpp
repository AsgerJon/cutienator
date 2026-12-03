//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/6.12.0/QtOpcUa/private/qopcuahistoryreadresponseimpl_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtOpcUa/QtOpcUa>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpcUa/6.12.0/QtOpcUa/private/qopcuahistoryreadresponseimpl_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtOpcUa/qopcuahistoryreadrawrequest.h>
#include <QtOpcUa/qopcuahistoryreadeventrequest.h>
#include <QtOpcUa/qopcuahistorydata.h>
#include <QtOpcUa/qopcuahistoryevent.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QOpcUaHistoryReadResponseImpl that Python can take functions over in. Every QOpcUaHistoryReadResponseImpl
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpcUaHistoryReadResponseImplCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpcUaHistoryReadResponseImplCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaHistoryReadResponseImplCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaHistoryReadResponseImplCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaHistoryReadResponseImplCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaHistoryReadResponseImplCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpcUaHistoryReadResponseImplCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOpcUaHistoryReadResponseImpl : public QOpcUaHistoryReadResponseImpl {
public:
  using QOpcUaHistoryReadResponseImpl::QOpcUaHistoryReadResponseImpl;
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
      CuteQOpcUaHistoryReadResponseImplCall0 call = reinterpret_cast<CuteQOpcUaHistoryReadResponseImplCall0>(taken[0]);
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
      CuteQOpcUaHistoryReadResponseImplCall1 call = reinterpret_cast<CuteQOpcUaHistoryReadResponseImplCall1>(taken[1]);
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
      CuteQOpcUaHistoryReadResponseImplCall2 call = reinterpret_cast<CuteQOpcUaHistoryReadResponseImplCall2>(taken[2]);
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
      CuteQOpcUaHistoryReadResponseImplCall3 call = reinterpret_cast<CuteQOpcUaHistoryReadResponseImplCall3>(taken[3]);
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
      CuteQOpcUaHistoryReadResponseImplCall4 call = reinterpret_cast<CuteQOpcUaHistoryReadResponseImplCall4>(taken[4]);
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
      CuteQOpcUaHistoryReadResponseImplCall5 call = reinterpret_cast<CuteQOpcUaHistoryReadResponseImplCall5>(taken[5]);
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
      CuteQOpcUaHistoryReadResponseImplCall6 call = reinterpret_cast<CuteQOpcUaHistoryReadResponseImplCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QOpcUaHistoryReadResponseImpl::metaObject();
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
    return QOpcUaHistoryReadResponseImpl::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOpcUaHistoryReadResponseImpl::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QOpcUaHistoryReadResponseImpl10metaObjectEv(
    const QOpcUaHistoryReadResponseImpl *self) {
  return self->metaObject();
}

//  void *QOpcUaHistoryReadResponseImpl::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QOpcUaHistoryReadResponseImpl11qt_metacastEPKc(
    QOpcUaHistoryReadResponseImpl *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOpcUaHistoryReadResponseImpl::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QOpcUaHistoryReadResponseImpl11qt_metacallEN11QMetaObject4CallEiPPv(
    QOpcUaHistoryReadResponseImpl *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOpcUaHistoryReadResponseImpl::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QOpcUaHistoryReadResponseImpl2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOpcUaHistoryReadResponseImpl::tr(s, c, n));
}

//  QOpcUaHistoryReadResponseImpl::QOpcUaHistoryReadResponseImpl(const
//      QOpcUaHistoryReadRawRequest &request)
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadResponseImpl *ritual_ZN29QOpcUaHistoryReadResponseImplC1ERK27QOpcUaHistoryReadRawRequest(
    const QOpcUaHistoryReadRawRequest *request) {
  return new CuteQOpcUaHistoryReadResponseImpl(*request);
}

//  QOpcUaHistoryReadResponseImpl::QOpcUaHistoryReadResponseImpl(const
//      QOpcUaHistoryReadEventRequest &request)
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadResponseImpl *ritual_ZN29QOpcUaHistoryReadResponseImplC1ERK29QOpcUaHistoryReadEventRequest(
    const QOpcUaHistoryReadEventRequest *request) {
  return new CuteQOpcUaHistoryReadResponseImpl(*request);
}

//  QOpcUaHistoryReadResponseImpl::~QOpcUaHistoryReadResponseImpl()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImplD1Ev(
    QOpcUaHistoryReadResponseImpl *self) {
  delete self;
}

//  bool QOpcUaHistoryReadResponseImpl::hasMoreData() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QOpcUaHistoryReadResponseImpl11hasMoreDataEv(
    const QOpcUaHistoryReadResponseImpl *self) {
  return self->hasMoreData();
}

//  bool QOpcUaHistoryReadResponseImpl::readMoreData()
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QOpcUaHistoryReadResponseImpl12readMoreDataEv(
    QOpcUaHistoryReadResponseImpl *self) {
  return self->readMoreData();
}

//  QOpcUaHistoryReadResponse::State QOpcUaHistoryReadResponseImpl::state()
//      const
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadResponse::State ritual_ZNK29QOpcUaHistoryReadResponseImpl5stateEv(
    const QOpcUaHistoryReadResponseImpl *self) {
  return self->state();
}

//  bool QOpcUaHistoryReadResponseImpl::releaseContinuationPoints()
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QOpcUaHistoryReadResponseImpl25releaseContinuationPointsEv(
    QOpcUaHistoryReadResponseImpl *self) {
  return self->releaseContinuationPoints();
}

//  QList<QOpcUaHistoryData> QOpcUaHistoryReadResponseImpl::data() const
extern "C" Q_DECL_EXPORT
QList<QOpcUaHistoryData> *ritual_ZNK29QOpcUaHistoryReadResponseImpl4dataEv(
    const QOpcUaHistoryReadResponseImpl *self) {
  return new QList<QOpcUaHistoryData>(self->data());
}

//  QList<QOpcUaHistoryEvent> QOpcUaHistoryReadResponseImpl::events() const
extern "C" Q_DECL_EXPORT
QList<QOpcUaHistoryEvent> *ritual_ZNK29QOpcUaHistoryReadResponseImpl6eventsEv(
    const QOpcUaHistoryReadResponseImpl *self) {
  return new QList<QOpcUaHistoryEvent>(self->events());
}

//  QOpcUa::UaStatusCode QOpcUaHistoryReadResponseImpl::serviceResult() const
extern "C" Q_DECL_EXPORT
QOpcUa::UaStatusCode ritual_ZNK29QOpcUaHistoryReadResponseImpl13serviceResultEv(
    const QOpcUaHistoryReadResponseImpl *self) {
  return self->serviceResult();
}

//  void QOpcUaHistoryReadResponseImpl::handleDataAvailable(const
//      QList<QOpcUaHistoryData> &data, const QList<QByteArray>
//      &continuationPoints, QOpcUa::UaStatusCode serviceResult, quint64
//      responseHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl19handleDataAvailableERK5QListI17QOpcUaHistoryDataERKS0_I10QByteArrayEN6QOpcUa12UaStatusCodeEy(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<QOpcUaHistoryData> *data,
    const QList<QByteArray> *continuationPoints,
    QOpcUa::UaStatusCode serviceResult,
    quint64 responseHandle) {
  self->handleDataAvailable(
      *data,
      *continuationPoints,
      serviceResult,
      responseHandle);
}

//  void QOpcUaHistoryReadResponseImpl::handleEventsAvailable(const
//      QList<QOpcUaHistoryEvent> &data, const QList<QByteArray>
//      &continuationPoints, QOpcUa::UaStatusCode serviceResult, quint64
//      responseHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl21handleEventsAvailableERK5QListI18QOpcUaHistoryEventERKS0_I10QByteArrayEN6QOpcUa12UaStatusCodeEy(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<QOpcUaHistoryEvent> *data,
    const QList<QByteArray> *continuationPoints,
    QOpcUa::UaStatusCode serviceResult,
    quint64 responseHandle) {
  self->handleEventsAvailable(
      *data,
      *continuationPoints,
      serviceResult,
      responseHandle);
}

//  void QOpcUaHistoryReadResponseImpl::handleRequestError(quint64
//      requestHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl18handleRequestErrorEy(
    QOpcUaHistoryReadResponseImpl *self,
    quint64 requestHandle) {
  self->handleRequestError(requestHandle);
}

//  quint64 QOpcUaHistoryReadResponseImpl::handle() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK29QOpcUaHistoryReadResponseImpl6handleEv(
    const QOpcUaHistoryReadResponseImpl *self) {
  return self->handle();
}

//  void QOpcUaHistoryReadResponseImpl::historyReadRawRequested(QOpcUaHistory
//      ReadRawRequest request, QList<QByteArray> continuationPoints, bool
//      releaseContinuationPoints, quint64 handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl23historyReadRawRequestedE27QOpcUaHistoryReadRawRequest5QListI10QByteArrayEby(
    QOpcUaHistoryReadResponseImpl *self,
    const QOpcUaHistoryReadRawRequest *request,
    const QList<QByteArray> *continuationPoints,
    bool releaseContinuationPoints,
    quint64 handle) {
  self->historyReadRawRequested(
      *request,
      *continuationPoints,
      releaseContinuationPoints,
      handle);
}

//  void QOpcUaHistoryReadResponseImpl::historyReadEventsRequested(QOpcUaHist
//      oryReadEventRequest request, QList<QByteArray> continuationPoints,
//      bool releaseContinuationPoints, quint64 handle)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl26historyReadEventsRequestedE29QOpcUaHistoryReadEventRequest5QListI10QByteArrayEby(
    QOpcUaHistoryReadResponseImpl *self,
    const QOpcUaHistoryReadEventRequest *request,
    const QList<QByteArray> *continuationPoints,
    bool releaseContinuationPoints,
    quint64 handle) {
  self->historyReadEventsRequested(
      *request,
      *continuationPoints,
      releaseContinuationPoints,
      handle);
}

//  void QOpcUaHistoryReadResponseImpl::readHistoryDataFinished(QList<QOpcUaH
//      istoryData> results, QOpcUa::UaStatusCode serviceResult)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl23readHistoryDataFinishedE5QListI17QOpcUaHistoryDataEN6QOpcUa12UaStatusCodeE(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<QOpcUaHistoryData> *results,
    QOpcUa::UaStatusCode serviceResult) {
  self->readHistoryDataFinished(*results, serviceResult);
}

//  void QOpcUaHistoryReadResponseImpl::readHistoryEventsFinished(QList<QOpcU
//      aHistoryEvent> results, QOpcUa::UaStatusCode serviceResult)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl25readHistoryEventsFinishedE5QListI18QOpcUaHistoryEventEN6QOpcUa12UaStatusCodeE(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<QOpcUaHistoryEvent> *results,
    QOpcUa::UaStatusCode serviceResult) {
  self->readHistoryEventsFinished(*results, serviceResult);
}

//  void QOpcUaHistoryReadResponseImpl::stateChanged(QOpcUaHistoryReadRespons
//      e::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl12stateChangedEN25QOpcUaHistoryReadResponse5StateE(
    QOpcUaHistoryReadResponseImpl *self,
    QOpcUaHistoryReadResponse::State state) {
  self->stateChanged(state);
}

//  void
//      QOpcUaHistoryReadResponseImpl::setState(QOpcUaHistoryReadResponse::St
//      ate state)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOpcUaHistoryReadResponseImpl8setStateEN25QOpcUaHistoryReadResponse5StateE(
    QOpcUaHistoryReadResponseImpl *self,
    QOpcUaHistoryReadResponse::State state) {
  self->setState(state);
}

//  QOpcUaHistoryReadRawRequest QOpcUaHistoryReadResponseImpl::createReadRawR
//      equestWithContinuationPoints()
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadRawRequest *ritual_ZN29QOpcUaHistoryReadResponseImpl42createReadRawRequestWithContinuationPointsEv(
    QOpcUaHistoryReadResponseImpl *self) {
  return new QOpcUaHistoryReadRawRequest(
      self->createReadRawRequestWithContinuationPoints());
}

//  QOpcUaHistoryReadEventRequest
//      QOpcUaHistoryReadResponseImpl::createEventRequestWithContinuationPoin
//      ts()
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadEventRequest *ritual_ZN29QOpcUaHistoryReadResponseImpl40createEventRequestWithContinuationPointsEv(
    QOpcUaHistoryReadResponseImpl *self) {
  return new QOpcUaHistoryReadEventRequest(
      self->createEventRequestWithContinuationPoints());
}

//  a Python function taken by a CuteQOpcUaHistoryReadResponseImpl, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpcUaHistoryReadResponseImpl(
    QOpcUaHistoryReadResponseImpl *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpcUaHistoryReadResponseImpl *>(self)->take(key, call);
}

//  the method list moc wrote for QOpcUaHistoryReadResponseImpl, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpcUaHistoryReadResponseImpl() {
  return &QOpcUaHistoryReadResponseImpl::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QOpcUaHistoryReadResponse::State
//      QOpcUaHistoryReadResponseImpl::m_state
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadResponse::State ritual_get_29QOpcUaHistoryReadResponseImpl7m_state(
    QOpcUaHistoryReadResponseImpl *self) {
  return self->m_state;
}

//  writes the data member QOpcUaHistoryReadResponse::State
//      QOpcUaHistoryReadResponseImpl::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl7m_state(
    QOpcUaHistoryReadResponseImpl *self,
    QOpcUaHistoryReadResponse::State value) {
  self->m_state = value;
}

//  reads the data member QList<QByteArray>
//      QOpcUaHistoryReadResponseImpl::m_continuationPoints
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_29QOpcUaHistoryReadResponseImpl20m_continuationPoints(
    QOpcUaHistoryReadResponseImpl *self) {
  return &self->m_continuationPoints;
}

//  writes the data member QList<QByteArray>
//      QOpcUaHistoryReadResponseImpl::m_continuationPoints
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl20m_continuationPoints(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<QByteArray> *value) {
  self->m_continuationPoints = *value;
}

//  reads the data member RequestType
//      QOpcUaHistoryReadResponseImpl::m_requestType
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadResponseImpl::RequestType ritual_get_29QOpcUaHistoryReadResponseImpl13m_requestType(
    QOpcUaHistoryReadResponseImpl *self) {
  return self->m_requestType;
}

//  writes the data member RequestType
//      QOpcUaHistoryReadResponseImpl::m_requestType
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl13m_requestType(
    QOpcUaHistoryReadResponseImpl *self,
    QOpcUaHistoryReadResponseImpl::RequestType value) {
  self->m_requestType = value;
}

//  reads the data member QOpcUaHistoryReadRawRequest
//      QOpcUaHistoryReadResponseImpl::m_readRawRequest
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadRawRequest *ritual_get_29QOpcUaHistoryReadResponseImpl16m_readRawRequest(
    QOpcUaHistoryReadResponseImpl *self) {
  return &self->m_readRawRequest;
}

//  writes the data member QOpcUaHistoryReadRawRequest
//      QOpcUaHistoryReadResponseImpl::m_readRawRequest
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl16m_readRawRequest(
    QOpcUaHistoryReadResponseImpl *self,
    const QOpcUaHistoryReadRawRequest *value) {
  self->m_readRawRequest = *value;
}

//  reads the data member QOpcUaHistoryReadEventRequest
//      QOpcUaHistoryReadResponseImpl::m_readEventRequest
extern "C" Q_DECL_EXPORT
QOpcUaHistoryReadEventRequest *ritual_get_29QOpcUaHistoryReadResponseImpl18m_readEventRequest(
    QOpcUaHistoryReadResponseImpl *self) {
  return &self->m_readEventRequest;
}

//  writes the data member QOpcUaHistoryReadEventRequest
//      QOpcUaHistoryReadResponseImpl::m_readEventRequest
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl18m_readEventRequest(
    QOpcUaHistoryReadResponseImpl *self,
    const QOpcUaHistoryReadEventRequest *value) {
  self->m_readEventRequest = *value;
}

//  reads the data member QList<QOpcUaHistoryData>
//      QOpcUaHistoryReadResponseImpl::m_data
extern "C" Q_DECL_EXPORT
QList<QOpcUaHistoryData> *ritual_get_29QOpcUaHistoryReadResponseImpl6m_data(
    QOpcUaHistoryReadResponseImpl *self) {
  return &self->m_data;
}

//  writes the data member QList<QOpcUaHistoryData>
//      QOpcUaHistoryReadResponseImpl::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl6m_data(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<QOpcUaHistoryData> *value) {
  self->m_data = *value;
}

//  reads the data member QList<QOpcUaHistoryEvent>
//      QOpcUaHistoryReadResponseImpl::m_events
extern "C" Q_DECL_EXPORT
QList<QOpcUaHistoryEvent> *ritual_get_29QOpcUaHistoryReadResponseImpl8m_events(
    QOpcUaHistoryReadResponseImpl *self) {
  return &self->m_events;
}

//  writes the data member QList<QOpcUaHistoryEvent>
//      QOpcUaHistoryReadResponseImpl::m_events
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl8m_events(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<QOpcUaHistoryEvent> *value) {
  self->m_events = *value;
}

//  reads the data member QOpcUa::UaStatusCode
//      QOpcUaHistoryReadResponseImpl::m_serviceResult
extern "C" Q_DECL_EXPORT
QOpcUa::UaStatusCode ritual_get_29QOpcUaHistoryReadResponseImpl15m_serviceResult(
    QOpcUaHistoryReadResponseImpl *self) {
  return self->m_serviceResult;
}

//  writes the data member QOpcUa::UaStatusCode
//      QOpcUaHistoryReadResponseImpl::m_serviceResult
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl15m_serviceResult(
    QOpcUaHistoryReadResponseImpl *self,
    QOpcUa::UaStatusCode value) {
  self->m_serviceResult = value;
}

//  reads the data member QList<int>
//      QOpcUaHistoryReadResponseImpl::m_dataMapping
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_29QOpcUaHistoryReadResponseImpl13m_dataMapping(
    QOpcUaHistoryReadResponseImpl *self) {
  return &self->m_dataMapping;
}

//  writes the data member QList<int>
//      QOpcUaHistoryReadResponseImpl::m_dataMapping
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl13m_dataMapping(
    QOpcUaHistoryReadResponseImpl *self,
    const QList<int> *value) {
  self->m_dataMapping = *value;
}

//  reads the data member quint64 QOpcUaHistoryReadResponseImpl::m_handle
extern "C" Q_DECL_EXPORT
quint64 ritual_get_29QOpcUaHistoryReadResponseImpl8m_handle(
    QOpcUaHistoryReadResponseImpl *self) {
  return self->m_handle;
}

//  writes the data member quint64 QOpcUaHistoryReadResponseImpl::m_handle
extern "C" Q_DECL_EXPORT
void ritual_set_29QOpcUaHistoryReadResponseImpl8m_handle(
    QOpcUaHistoryReadResponseImpl *self,
    quint64 value) {
  self->m_handle = value;
}
