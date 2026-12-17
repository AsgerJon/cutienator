//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobject.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  instances of templates of the class: 3. Kept as it is when the generator
//  runs again. Edited by hand on 2026-12-16 (the ledger's P128): the Cute++
//  class answers for the properties of a class of Python and for what QML
//  adds to one object, and 'ritual_cute_placed_size_QObject' and
//  'ritual_cute_place_QObject' added, for a class of Python that is a type
//  of QML. Kept as it is when RitualGenerator writes the file again.
#include <QtCore/qset.h>
#include <new>
#include <QtCore/qglobal.h>
#if !defined(QT_NO_QOBJECT)
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qnamespace.h>
#include <QtCore/qobjectdefs.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/QString>
#if QT_CONFIG(regularexpression)
#include <QtCore/qregularexpression.h>
#endif  // QT_CONFIG(regularexpression)

//  Only a class built on QObject may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQObject : QObject {
  using QObject::timerEvent;
  using QObject::childEvent;
  using QObject::customEvent;
  using QObject::connectNotify;
  using QObject::disconnectNotify;
};

//  A QObject that Python can take functions over in. Every QObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQObjectCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQObjectCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQObjectCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQObject : public QObject {
public:
  using QObject::QObject;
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
      CuteQObjectCall0 call = reinterpret_cast<CuteQObjectCall0>(taken[0]);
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
      CuteQObjectCall1 call = reinterpret_cast<CuteQObjectCall1>(taken[1]);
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
      CuteQObjectCall2 call = reinterpret_cast<CuteQObjectCall2>(taken[2]);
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
      CuteQObjectCall3 call = reinterpret_cast<CuteQObjectCall3>(taken[3]);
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
      CuteQObjectCall4 call = reinterpret_cast<CuteQObjectCall4>(taken[4]);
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
      CuteQObjectCall5 call = reinterpret_cast<CuteQObjectCall5>(taken[5]);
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
      CuteQObjectCall6 call = reinterpret_cast<CuteQObjectCall6>(taken[6]);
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

  //  By hand on 2026-12-16: what QML adds to one object, as the
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QObject::metaObject();
  }
  //  The function reading and writing the properties of the list
  //  (cuteMetaProperty of cute_slot_object), handed over by
  //  ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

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
    //  By hand on 2026-12-16: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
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
    return QObject::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QObject::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QObject10metaObjectEv(const QObject *self) {
  return self->metaObject();
}

//  void *QObject::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QObject11qt_metacastEPKc(QObject *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QObject::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QObject11qt_metacallEN11QMetaObject4CallEiPPv(
    QObject *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QObject::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QObject2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QObject::tr(s, c, n));
}



//  QObject::QObject(QObject *parent)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN7QObjectC1EPS_(QObject *parent) {
  return new CuteQObject(parent);
}

//  By hand on 2026-12-16 (the ledger's P128): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQObject final : public CuteQObject {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQObject(CuteEnd end)
      : CuteQObject(nullptr), cuteEnd(end) {}
  ~CutePlacedQObject() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QObject(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQObject));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_place_QObject(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQObject(
      reinterpret_cast<CutePlacedQObject::CuteEnd>(end));
}

//  QObject::~QObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObjectD1Ev(QObject *self) {
  delete self;
}

//  bool QObject::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject5eventEP6QEvent(QObject *self, QEvent *event) {
  return self->event(event);
}

//  bool QObject::eventFilter(QObject *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject11eventFilterEPS_P6QEvent(
    QObject *self,
    QObject *watched,
    QEvent *event) {
  return self->eventFilter(watched, event);
}

//  QString QObject::objectName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QObject10objectNameEv(const QObject *self) {
  return new QString(self->objectName());
}

//  void QObject::setObjectName(QAnyStringView name)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject13setObjectNameE14QAnyStringView(
    QObject *self,
    const QString *name) {
  self->setObjectName(QAnyStringView(*name));
}

//  QBindable<QString> QObject::bindableObjectName()
extern "C" Q_DECL_EXPORT
QBindable<QString> *ritual_ZN7QObject18bindableObjectNameEv(QObject *self) {
  return new QBindable<QString>(self->bindableObjectName());
}

//  bool QObject::isWidgetType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject12isWidgetTypeEv(const QObject *self) {
  return self->isWidgetType();
}

//  bool QObject::isWindowType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject12isWindowTypeEv(const QObject *self) {
  return self->isWindowType();
}

//  bool QObject::isQuickItemType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject15isQuickItemTypeEv(const QObject *self) {
  return self->isQuickItemType();
}

//  bool QObject::isQmlExposed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject12isQmlExposedEv(const QObject *self) {
  return self->isQmlExposed();
}

//  bool QObject::signalsBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject14signalsBlockedEv(const QObject *self) {
  return self->signalsBlocked();
}

//  bool QObject::blockSignals(bool b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject12blockSignalsEb(QObject *self, bool b) {
  return self->blockSignals(b);
}

//  QThread *QObject::thread() const
extern "C" Q_DECL_EXPORT
QThread *ritual_ZNK7QObject6threadEv(const QObject *self) {
  return self->thread();
}

//  bool QObject::moveToThread(QThread *thread, Qt::Disambiguated_t a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject12moveToThreadEP7QThreadN2Qt15Disambiguated_tE(
    QObject *self,
    QThread *thread,
    const Qt::Disambiguated_t *a1) {
  return self->moveToThread(thread, *a1);
}

//  int QObject::startTimer(int interval, Qt::TimerType timerType)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QObject10startTimerEiN2Qt9TimerTypeE(
    QObject *self,
    int interval,
    Qt::TimerType timerType) {
  return self->startTimer(interval, timerType);
}

//  int QObject::startTimer(std::chrono::nanoseconds time, Qt::TimerType
//      timerType)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QObject10startTimerENSt6chrono8durationIlSt5ratioILl1ELl1000000000EEEEN2Qt9TimerTypeE(
    QObject *self,
    long long time,
    Qt::TimerType timerType) {
  return self->startTimer(std::chrono::nanoseconds(time), timerType);
}

//  void QObject::killTimer(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject9killTimerEi(QObject *self, int id) {
  self->killTimer(id);
}

//  void QObject::killTimer(Qt::TimerId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject9killTimerEN2Qt7TimerIdE(
    QObject *self,
    Qt::TimerId id) {
  self->killTimer(id);
}

//  const QObjectList &QObject::children() const
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_ZNK7QObject8childrenEv(const QObject *self) {
  return new QList<QObject *>(self->children());
}

//  void QObject::setParent(QObject *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject9setParentEPS_(QObject *self, QObject *parent) {
  self->setParent(parent);
}

//  void QObject::installEventFilter(QObject *filterObj)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject18installEventFilterEPS_(
    QObject *self,
    QObject *filterObj) {
  self->installEventFilter(filterObj);
}

//  void QObject::removeEventFilter(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject17removeEventFilterEPS_(QObject *self, QObject *obj) {
  self->removeEventFilter(obj);
}

//  QMetaObject::Connection QObject::connect(const QObject *sender, const
//      char *signal, const QObject *receiver, const char *member,
//      Qt::ConnectionType a4)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN7QObject7connectEPKS_PKcS1_S3_N2Qt14ConnectionTypeE(
    const QObject *sender,
    const char *signal,
    const QObject *receiver,
    const char *member,
    Qt::ConnectionType a4) {
  return new QMetaObject::Connection(
      QObject::connect(
          sender,
          signal,
          receiver,
          member,
          a4));
}

//  QMetaObject::Connection QObject::connect(const QObject *sender, const
//      QMetaMethod &signal, const QObject *receiver, const QMetaMethod
//      &method, Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN7QObject7connectEPKS_RK11QMetaMethodS1_S4_N2Qt14ConnectionTypeE(
    const QObject *sender,
    const QMetaMethod *signal,
    const QObject *receiver,
    const QMetaMethod *method,
    Qt::ConnectionType type) {
  return new QMetaObject::Connection(
      QObject::connect(
          sender,
          *signal,
          receiver,
          *method,
          type));
}

//  QMetaObject::Connection QObject::connect(const QObject *sender, const
//      char *signal, const char *member, Qt::ConnectionType type) const
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZNK7QObject7connectEPKS_PKcS3_N2Qt14ConnectionTypeE(
    const QObject *self,
    const QObject *sender,
    const char *signal,
    const char *member,
    Qt::ConnectionType type) {
  return new QMetaObject::Connection(
      self->connect(
          sender,
          signal,
          member,
          type));
}

//  bool QObject::disconnect(const QObject *sender, const char *signal, const
//      QObject *receiver, const char *member)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject10disconnectEPKS_PKcS1_S3_(
    const QObject *sender,
    const char *signal,
    const QObject *receiver,
    const char *member) {
  return QObject::disconnect(sender, signal, receiver, member);
}

//  bool QObject::disconnect(const QObject *sender, const QMetaMethod
//      &signal, const QObject *receiver, const QMetaMethod &member)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject10disconnectEPKS_RK11QMetaMethodS1_S4_(
    const QObject *sender,
    const QMetaMethod *signal,
    const QObject *receiver,
    const QMetaMethod *member) {
  return QObject::disconnect(sender, *signal, receiver, *member);
}

//  bool QObject::disconnect(const char *signal, const QObject *receiver,
//      const char *member) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject10disconnectEPKcPKS_S1_(
    const QObject *self,
    const char *signal,
    const QObject *receiver,
    const char *member) {
  return self->disconnect(signal, receiver, member);
}

//  bool QObject::disconnect(const QObject *receiver, const char *member)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject10disconnectEPKS_PKc(
    const QObject *self,
    const QObject *receiver,
    const char *member) {
  return self->disconnect(receiver, member);
}

#if !defined(QT_NO_DISCONNECT_CONST_CONNECTION)
//  bool QObject::disconnect(const QMetaObject::Connection &a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject10disconnectERKN11QMetaObject10ConnectionE(
    const QMetaObject::Connection *a0) {
  return QObject::disconnect(*a0);
}
#endif  // !defined(QT_NO_DISCONNECT_CONST_CONNECTION)

//  bool QObject::disconnect(QMetaObject::Connection &a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject10disconnectERN11QMetaObject10ConnectionE(
    QMetaObject::Connection *a0) {
  return QObject::disconnect(*a0);
}

//  bool QObject::disconnect(QMetaObject::Connection &&conn)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject10disconnectEON11QMetaObject10ConnectionE(
    QMetaObject::Connection *conn) {
  return QObject::disconnect(std::move(*conn));
}

//  void QObject::dumpObjectTree() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QObject14dumpObjectTreeEv(const QObject *self) {
  self->dumpObjectTree();
}

//  void QObject::dumpObjectInfo() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7QObject14dumpObjectInfoEv(const QObject *self) {
  self->dumpObjectInfo();
}

//  bool QObject::setProperty(const char *name, const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject11setPropertyEPKcRK8QVariant(
    QObject *self,
    const char *name,
    const QVariant *value) {
  return self->setProperty(name, *value);
}

//  bool QObject::setProperty(const char *name, QVariant &&value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN7QObject11setPropertyEPKcO8QVariant(
    QObject *self,
    const char *name,
    QVariant *value) {
  return self->setProperty(name, std::move(*value));
}

//  QVariant QObject::property(const char *name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK7QObject8propertyEPKc(
    const QObject *self,
    const char *name) {
  return new QVariant(self->property(name));
}

//  QList<QByteArray> QObject::dynamicPropertyNames() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK7QObject20dynamicPropertyNamesEv(
    const QObject *self) {
  return new QList<QByteArray>(self->dynamicPropertyNames());
}

//  QBindingStorage *QObject::bindingStorage()
extern "C" Q_DECL_EXPORT
QBindingStorage *ritual_ZN7QObject14bindingStorageEv(QObject *self) {
  return self->bindingStorage();
}

//  const QBindingStorage *QObject::bindingStorage() const
extern "C" Q_DECL_EXPORT
const QBindingStorage *ritual_ZNK7QObject14bindingStorageEv(
    const QObject *self) {
  return self->bindingStorage();
}

//  void QObject::destroyed(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject9destroyedEPS_(QObject *self, QObject *a0) {
  self->destroyed(a0);
}


//  QObject *QObject::parent() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK7QObject6parentEv(const QObject *self) {
  return self->parent();
}

//  bool QObject::inherits(const char *classname) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject8inheritsEPKc(
    const QObject *self,
    const char *classname) {
  return self->inherits(classname);
}

//  void QObject::deleteLater()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject11deleteLaterEv(QObject *self) {
  self->deleteLater();
}

//  QObject *QObject::sender() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK7QObject6senderEv(const QObject *self) {
  return self->sender();
}

//  int QObject::senderSignalIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QObject17senderSignalIndexEv(const QObject *self) {
  return self->senderSignalIndex();
}

//  int QObject::receivers(const char *signal) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QObject9receiversEPKc(
    const QObject *self,
    const char *signal) {
  return self->receivers(signal);
}

//  bool QObject::isSignalConnected(const QMetaMethod &signal) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QObject17isSignalConnectedERK11QMetaMethod(
    const QObject *self,
    const QMetaMethod *signal) {
  return self->isSignalConnected(*signal);
}

//  void QObject::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject10timerEventEP11QTimerEvent(
    QObject *self,
    QTimerEvent *event) {
  self->timerEvent(event);
}

//  void QObject::childEvent(QChildEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject10childEventEP11QChildEvent(
    QObject *self,
    QChildEvent *event) {
  self->childEvent(event);
}

//  void QObject::customEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject11customEventEP6QEvent(QObject *self, QEvent *event) {
  self->customEvent(event);
}

//  void QObject::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject13connectNotifyERK11QMetaMethod(
    QObject *self,
    const QMetaMethod *signal) {
  self->connectNotify(*signal);
}

//  void QObject::disconnectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QObject16disconnectNotifyERK11QMetaMethod(
    QObject *self,
    const QMetaMethod *signal) {
  self->disconnectNotify(*signal);
}






//  a Python function taken by a CuteQObject, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QObject(QObject *self, const char *key, void *call) {
  return static_cast<CuteQObject *>(self)->take(key, call);
}

//  the method list moc wrote for QObject, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QObject() {
  return &QObject::staticMetaObject;
}

//  bool QObject::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QObject5eventEP6QEvent(QObject *self, QEvent *event) {
  return self->QObject::event(event);
}

//  bool QObject::eventFilter(QObject *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN7QObject11eventFilterEPS_P6QEvent(
    QObject *self,
    QObject *watched,
    QEvent *event) {
  return self->QObject::eventFilter(watched, event);
}

//  void QObject::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QObject10timerEventEP11QTimerEvent(
    QObject *self,
    QTimerEvent *event) {
  static_cast<OwnQObject *>(self)->OwnQObject::timerEvent(event);
}

//  void QObject::childEvent(QChildEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QObject10childEventEP11QChildEvent(
    QObject *self,
    QChildEvent *event) {
  static_cast<OwnQObject *>(self)->OwnQObject::childEvent(event);
}

//  void QObject::customEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QObject11customEventEP6QEvent(
    QObject *self,
    QEvent *event) {
  static_cast<OwnQObject *>(self)->OwnQObject::customEvent(event);
}

//  void QObject::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QObject13connectNotifyERK11QMetaMethod(
    QObject *self,
    const QMetaMethod *signal) {
  static_cast<OwnQObject *>(self)->OwnQObject::connectNotify(*signal);
}

//  void QObject::disconnectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN7QObject16disconnectNotifyERK11QMetaMethod(
    QObject *self,
    const QMetaMethod *signal) {
  static_cast<OwnQObject *>(self)->OwnQObject::disconnectNotify(*signal);
}

//  QList<QObject *>::QList()
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_list_make_QObject_ptr() {
  return new QList<QObject *>();
}

//  void QList<QObject *>::append(const QObject * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QObject_ptr(QList<QObject *> *self, QObject *element) {
  self->append(element);
}

//  qsizetype QList<QObject *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QObject_ptr(const QList<QObject *> *self) {
  return self->size();
}

//  const QObject * &QList<QObject *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QObject *ritual_list_at_QObject_ptr(
    const QList<QObject *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QObject *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QObject_ptr(QList<QObject *> *self) {
  delete self;
}

//  QHash<int, QObject *>: QHash<int, QObject *>()
extern "C" Q_DECL_EXPORT
QHash<int, QObject *> *ritual_map_make_QHash_int_QObject_ptr() {
  return new QHash<int, QObject *>();
}

//  QHash<int, QObject *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QObject_ptr(
    QHash<int, QObject *> *self,
    int key,
    QObject *value) {
  self->insert(key, value);
}

//  QHash<int, QObject *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QObject_ptr(
    const QHash<int, QObject *> *self) {
  return self->size();
}

//  QHash<int, QObject *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QObject_ptr(
    const QHash<int, QObject *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QObject *>: the value at a place
extern "C" Q_DECL_EXPORT
QObject *ritual_map_value_QHash_int_QObject_ptr(
    const QHash<int, QObject *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, QObject *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QObject_ptr(
    const QHash<int, QObject *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QObject *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QObject *ritual_map_get_QHash_int_QObject_ptr(
    const QHash<int, QObject *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, QObject *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QObject_ptr(QHash<int, QObject *> *self) {
  delete self;
}

//  QHash<QString, QObject *>: QHash<QString, QObject *>()
extern "C" Q_DECL_EXPORT
QHash<QString, QObject *> *ritual_map_make_QHash_QString_QObject_ptr() {
  return new QHash<QString, QObject *>();
}

//  QHash<QString, QObject *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QObject_ptr(
    QHash<QString, QObject *> *self,
    const QString *key,
    QObject *value) {
  self->insert(*key, value);
}

//  QHash<QString, QObject *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QObject_ptr(
    const QHash<QString, QObject *> *self) {
  return self->size();
}

//  QHash<QString, QObject *>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QHash_QString_QObject_ptr(
    const QHash<QString, QObject *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QObject *>: the value at a place
extern "C" Q_DECL_EXPORT
QObject *ritual_map_value_QHash_QString_QObject_ptr(
    const QHash<QString, QObject *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QString, QObject *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QObject_ptr(
    const QHash<QString, QObject *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QObject *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QObject *ritual_map_get_QHash_QString_QObject_ptr(
    const QHash<QString, QObject *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QHash<QString, QObject *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QObject_ptr(
    QHash<QString, QObject *> *self) {
  delete self;
}

//  a QBindable<QString> a ritual of QObject gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QObject__QBindable_QString(QBindable<QString> *self) {
  delete self;
}

//  QObject *QObject::findChild<QObject *>(QAnyStringView aName,
//      Qt::FindChildOptions options) const
extern "C" Q_DECL_EXPORT
QObject * ritual_ZNK7QObject9findChildIPS_EET_14QAnyStringView6QFlagsIN2Qt15FindChildOptionEE(
    const QObject *self,
    const QString *aName,
    int options) {
  return self->findChild<QObject *>(
      QAnyStringView(*aName),
      QFlags<Qt::FindChildOption>::fromInt(options));
}

//  QList<QObject *> QObject::findChildren<QObject *>(QAnyStringView aName,
//      Qt::FindChildOptions options) const
extern "C" Q_DECL_EXPORT
QList<QObject *> * ritual_ZNK7QObject12findChildrenIPS_EE5QListIT_E14QAnyStringView6QFlagsIN2Qt15FindChildOptionEE(
    const QObject *self,
    const QString *aName,
    int options) {
  return new QList<QObject *>(self->findChildren<QObject *>(
      QAnyStringView(*aName),
      QFlags<Qt::FindChildOption>::fromInt(options)));
}

#if QT_CONFIG(regularexpression)
//  QList<QObject *> QObject::findChildren<QObject *>(const
//      QRegularExpression &re, Qt::FindChildOptions options) const
extern "C" Q_DECL_EXPORT
QList<QObject *> * ritual_ZNK7QObject12findChildrenIPS_EE5QListIT_ERK18QRegularExpression6QFlagsIN2Qt15FindChildOptionEE(
    const QObject *self,
    const QRegularExpression *re,
    int options) {
  return new QList<QObject *>(self->findChildren<QObject *>(
      *re, QFlags<Qt::FindChildOption>::fromInt(options)));
}
#endif  // QT_CONFIG(regularexpression)

#endif  // !defined(QT_NO_QOBJECT)

//  Added by hand on 2026-11-30: the rituals of QMap<int, QObject *>, which
//  the cute class calls; written as the generator writes those of other
//  maps.
#if !defined(QT_NO_QOBJECT)
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QObject *>: QMap<int, QObject *>()
extern "C" Q_DECL_EXPORT
QMap<int, QObject *> *ritual_map_make_QMap_int_QObject_ptr() {
  return new QMap<int, QObject *>();
}

//  QMap<int, QObject *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QObject_ptr(
    QMap<int, QObject *> *self,
    int key,
    QObject *value) {
  self->insert(key, value);
}

//  QMap<int, QObject *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QObject_ptr(
    const QMap<int, QObject *> *self) {
  return self->size();
}

//  QMap<int, QObject *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QObject_ptr(
    const QMap<int, QObject *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QObject *>: the value at a place
extern "C" Q_DECL_EXPORT
QObject *ritual_map_value_QMap_int_QObject_ptr(
    const QMap<int, QObject *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<int, QObject *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QObject_ptr(
    const QMap<int, QObject *> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QObject *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QObject *ritual_map_get_QMap_int_QObject_ptr(
    const QMap<int, QObject *> *self,
    int key) {
  return self->value(key);
}

//  QMap<int, QObject *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QObject_ptr(QMap<int, QObject *> *self) {
  delete self;
}
#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_QOBJECT)

//  QSet<QObject *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QObject *> *ritual_qset_make_QObject_ptr() {
  return new QSet<QObject *>();
}

//  void QSet<QObject *>::insert(const QObject * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QObject_ptr(QSet<QObject *> *self, QObject *element) {
  self->insert(element);
}

//  qsizetype QSet<QObject *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QObject_ptr(const QSet<QObject *> *self) {
  return self->size();
}

//  const QObject * &QSet<QObject *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QObject *ritual_qset_at_QObject_ptr(
    const QSet<QObject *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QObject *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QObject_ptr(QSet<QObject *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_QOBJECT)

//  QHash<QObject *, bool>: QHash<QObject *, bool>()
extern "C" Q_DECL_EXPORT
QHash<QObject *, bool> *ritual_map_make_QHash_QObject_ptr_bool() {
  return new QHash<QObject *, bool>();
}

//  QHash<QObject *, bool>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QObject_ptr_bool(
    QHash<QObject *, bool> *self,
    QObject *key,
    bool value) {
  self->insert(key, value);
}

//  QHash<QObject *, bool>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QObject_ptr_bool(
    const QHash<QObject *, bool> *self) {
  return self->size();
}

//  QHash<QObject *, bool>: the key at a place
extern "C" Q_DECL_EXPORT
QObject *ritual_map_key_QHash_QObject_ptr_bool(
    const QHash<QObject *, bool> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QObject *, bool>: the value at a place
extern "C" Q_DECL_EXPORT
bool ritual_map_value_QHash_QObject_ptr_bool(
    const QHash<QObject *, bool> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QObject *, bool>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QObject_ptr_bool(
    const QHash<QObject *, bool> *self,
    QObject *key) {
  return self->contains(key);
}

//  QHash<QObject *, bool>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_get_QHash_QObject_ptr_bool(
    const QHash<QObject *, bool> *self,
    QObject *key) {
  return self->value(key);
}

//  QHash<QObject *, bool>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QObject_ptr_bool(QHash<QObject *, bool> *self) {
  delete self;
}

#endif  // !defined(QT_NO_QOBJECT)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_QOBJECT)

//  the QMetaType of QList<QObject *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QObject_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QObject *>>());
}

//  the QMetaSequence of QList<QObject *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QObject_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QObject *>>());
}

//  the QMetaType of QSet<QObject *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QObject_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QObject *>>());
}

//  the QMetaSequence of QSet<QObject *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QObject_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QObject *>>());
}

//  the QMetaAssociation of QSet<QObject *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QObject_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QObject *>>());
}

//  the QMetaType of QHash<QObject *, bool>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QObject_ptr_bool() {
  return new QMetaType(QMetaType::fromType<QHash<QObject *, bool>>());
}

//  the QMetaAssociation of QHash<QObject *, bool>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QObject_ptr_bool() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QObject *, bool>>());
}

//  the QMetaType of QHash<QString, QObject *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QObject_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QObject *>>());
}

//  the QMetaAssociation of QHash<QString, QObject *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QObject_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QObject *>>());
}

//  the QMetaType of QHash<int, QObject *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QObject_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<int, QObject *>>());
}

//  the QMetaAssociation of QHash<int, QObject *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QObject_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QObject *>>());
}

//  the QMetaType of QMap<int, QObject *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QObject_ptr() {
  return new QMetaType(QMetaType::fromType<QMap<int, QObject *>>());
}

//  the QMetaAssociation of QMap<int, QObject *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QObject_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QObject *>>());
}

#endif  // !defined(QT_NO_QOBJECT)
