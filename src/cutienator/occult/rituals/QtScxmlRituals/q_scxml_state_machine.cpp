//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlstatemachine.h, Qt 6.12.0. Changes made here are lost, save
//  the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt. Edited by
//  hand on 2026-12-17: ritual_cute_scxml_connect_to_state,
//  ritual_cute_scxml_connect_to_event.
#include <QtScxml/qscxmlstatemachine.h>
#include <QtCore/qstring.h>
#include <QtScxml/qscxmlerror.h>
#include <QtCore/qvariant.h>
#include <QtCore/qobjectdefs.h>
#include <QtScxml/qscxmlinvokableservice.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QBindable>
#include <QtScxml/QScxmlDataModel>
#include <QtScxml/QScxmlCompiler>
#include <QtCore/QVariantMap>
#include <functional>
#include <QtCore/QList>
#include <QtScxml/QScxmlInvokableService>
#include <QtScxml/QScxmlTableData>
#include <QtScxml/qscxmlevent.h>
#include <memory>

//  A QScxmlStateMachine that Python can take functions over in. Every QScxmlStateMachine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlStateMachineCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScxmlStateMachineCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStateMachineCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStateMachineCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStateMachineCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStateMachineCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScxmlStateMachineCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScxmlStateMachine : public QScxmlStateMachine {
public:
  using QScxmlStateMachine::QScxmlStateMachine;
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
      CuteQScxmlStateMachineCall0 cuteCall = reinterpret_cast<CuteQScxmlStateMachineCall0>(taken[0]);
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
      CuteQScxmlStateMachineCall1 cuteCall = reinterpret_cast<CuteQScxmlStateMachineCall1>(taken[1]);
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
      CuteQScxmlStateMachineCall2 cuteCall = reinterpret_cast<CuteQScxmlStateMachineCall2>(taken[2]);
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
      CuteQScxmlStateMachineCall3 cuteCall = reinterpret_cast<CuteQScxmlStateMachineCall3>(taken[3]);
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
      CuteQScxmlStateMachineCall4 cuteCall = reinterpret_cast<CuteQScxmlStateMachineCall4>(taken[4]);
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
      CuteQScxmlStateMachineCall5 cuteCall = reinterpret_cast<CuteQScxmlStateMachineCall5>(taken[5]);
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
      CuteQScxmlStateMachineCall6 cuteCall = reinterpret_cast<CuteQScxmlStateMachineCall6>(taken[6]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QScxmlStateMachine::metaObject();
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
    return QScxmlStateMachine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScxmlStateMachine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QScxmlStateMachine10metaObjectEv(
    const QScxmlStateMachine *self) {
  return self->metaObject();
}

//  void *QScxmlStateMachine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QScxmlStateMachine11qt_metacastEPKc(
    QScxmlStateMachine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScxmlStateMachine::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QScxmlStateMachine11qt_metacallEN11QMetaObject4CallEiPPv(
    QScxmlStateMachine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScxmlStateMachine::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QScxmlStateMachine2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScxmlStateMachine::tr(s, c, n));
}

//  QScxmlStateMachine::QScxmlStateMachine(const QMetaObject *metaObject,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_ZN18QScxmlStateMachineC1EPK11QMetaObjectP7QObject(
    const QMetaObject *metaObject,
    QObject *parent) {
  return new CuteQScxmlStateMachine(metaObject, parent);
}

//  QScxmlStateMachine *QScxmlStateMachine::fromFile(const QString &fileName)
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_ZN18QScxmlStateMachine8fromFileERK7QString(
    const QString *fileName) {
  return QScxmlStateMachine::fromFile(*fileName);
}

//  QScxmlStateMachine *QScxmlStateMachine::fromData(QIODevice *data, const
//      QString &fileName)
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_ZN18QScxmlStateMachine8fromDataEP9QIODeviceRK7QString(
    QIODevice *data,
    const QString *fileName) {
  return QScxmlStateMachine::fromData(data, *fileName);
}

//  QList<QScxmlError> QScxmlStateMachine::parseErrors() const
extern "C" Q_DECL_EXPORT
QList<QScxmlError> *ritual_ZNK18QScxmlStateMachine11parseErrorsEv(
    const QScxmlStateMachine *self) {
  return new QList<QScxmlError>(self->parseErrors());
}

//  QString QScxmlStateMachine::sessionId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QScxmlStateMachine9sessionIdEv(
    const QScxmlStateMachine *self) {
  return new QString(self->sessionId());
}

//  bool QScxmlStateMachine::isInvoked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlStateMachine9isInvokedEv(
    const QScxmlStateMachine *self) {
  return self->isInvoked();
}

//  bool QScxmlStateMachine::isInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlStateMachine13isInitializedEv(
    const QScxmlStateMachine *self) {
  return self->isInitialized();
}

//  QBindable<bool> QScxmlStateMachine::bindableInitialized() const
extern "C" Q_DECL_EXPORT
QBindable<bool> *ritual_ZNK18QScxmlStateMachine19bindableInitializedEv(
    const QScxmlStateMachine *self) {
  return new QBindable<bool>(self->bindableInitialized());
}

//  void QScxmlStateMachine::setDataModel(QScxmlDataModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine12setDataModelEP15QScxmlDataModel(
    QScxmlStateMachine *self,
    QScxmlDataModel *model) {
  self->setDataModel(model);
}

//  QScxmlDataModel *QScxmlStateMachine::dataModel() const
extern "C" Q_DECL_EXPORT
QScxmlDataModel *ritual_ZNK18QScxmlStateMachine9dataModelEv(
    const QScxmlStateMachine *self) {
  return self->dataModel();
}

//  QBindable<QScxmlDataModel *> QScxmlStateMachine::bindableDataModel()
extern "C" Q_DECL_EXPORT
QBindable<QScxmlDataModel *> *ritual_ZN18QScxmlStateMachine17bindableDataModelEv(
    QScxmlStateMachine *self) {
  return new QBindable<QScxmlDataModel *>(self->bindableDataModel());
}

//  void QScxmlStateMachine::setLoader(QScxmlCompiler::Loader *loader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine9setLoaderEPN14QScxmlCompiler6LoaderE(
    QScxmlStateMachine *self,
    QScxmlCompiler::Loader *loader) {
  self->setLoader(loader);
}

//  QScxmlCompiler::Loader *QScxmlStateMachine::loader() const
extern "C" Q_DECL_EXPORT
QScxmlCompiler::Loader *ritual_ZNK18QScxmlStateMachine6loaderEv(
    const QScxmlStateMachine *self) {
  return self->loader();
}

//  QBindable<QScxmlCompiler::Loader *> QScxmlStateMachine::bindableLoader()
extern "C" Q_DECL_EXPORT
QBindable<QScxmlCompiler::Loader *> *ritual_ZN18QScxmlStateMachine14bindableLoaderEv(
    QScxmlStateMachine *self) {
  return new QBindable<QScxmlCompiler::Loader *>(self->bindableLoader());
}

//  bool QScxmlStateMachine::isRunning() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlStateMachine9isRunningEv(
    const QScxmlStateMachine *self) {
  return self->isRunning();
}

//  void QScxmlStateMachine::setRunning(bool running)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine10setRunningEb(
    QScxmlStateMachine *self,
    bool running) {
  self->setRunning(running);
}

//  QVariantMap QScxmlStateMachine::initialValues()
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZN18QScxmlStateMachine13initialValuesEv(
    QScxmlStateMachine *self) {
  return new QMap<QString, QVariant>(self->initialValues());
}

//  void QScxmlStateMachine::setInitialValues(const QVariantMap
//      &initialValues)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine16setInitialValuesERK4QMapI7QString8QVariantE(
    QScxmlStateMachine *self,
    const QMap<QString, QVariant> *initialValues) {
  self->setInitialValues(*initialValues);
}

//  QBindable<QVariantMap> QScxmlStateMachine::bindableInitialValues()
extern "C" Q_DECL_EXPORT
QBindable<QVariantMap> *ritual_ZN18QScxmlStateMachine21bindableInitialValuesEv(
    QScxmlStateMachine *self) {
  return new QBindable<QVariantMap>(self->bindableInitialValues());
}

//  QString QScxmlStateMachine::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QScxmlStateMachine4nameEv(
    const QScxmlStateMachine *self) {
  return new QString(self->name());
}

//  QStringList QScxmlStateMachine::stateNames(bool compress) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QScxmlStateMachine10stateNamesEb(
    const QScxmlStateMachine *self,
    bool compress) {
  return new QList<QString>(self->stateNames(compress));
}

//  QStringList QScxmlStateMachine::activeStateNames(bool compress) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QScxmlStateMachine16activeStateNamesEb(
    const QScxmlStateMachine *self,
    bool compress) {
  return new QList<QString>(self->activeStateNames(compress));
}

//  bool QScxmlStateMachine::isActive(const QString &scxmlStateName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlStateMachine8isActiveERK7QString(
    const QScxmlStateMachine *self,
    const QString *scxmlStateName) {
  return self->isActive(*scxmlStateName);
}

//  QMetaObject::Connection QScxmlStateMachine::connectToState(const QString
//      &scxmlStateName, const QObject *receiver, const char *method,
//      Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN18QScxmlStateMachine14connectToStateERK7QStringPK7QObjectPKcN2Qt14ConnectionTypeE(
    QScxmlStateMachine *self,
    const QString *scxmlStateName,
    const QObject *receiver,
    const char *method,
    Qt::ConnectionType type) {
  return new QMetaObject::Connection(
      self->connectToState(
          *scxmlStateName,
          receiver,
          method,
          type));
}

//  std::function<void (bool)> QScxmlStateMachine::onEntry(const QObject
//      *receiver, const char *method)
extern "C" Q_DECL_EXPORT
std::function<void (bool)> *ritual_ZN18QScxmlStateMachine7onEntryEPK7QObjectPKc(
    const QObject *receiver,
    const char *method) {
  return new std::function<void (bool)>(
      QScxmlStateMachine::onEntry(
          receiver,
          method));
}

//  std::function<void (bool)> QScxmlStateMachine::onExit(const QObject
//      *receiver, const char *method)
extern "C" Q_DECL_EXPORT
std::function<void (bool)> *ritual_ZN18QScxmlStateMachine6onExitEPK7QObjectPKc(
    const QObject *receiver,
    const char *method) {
  return new std::function<void (bool)>(
      QScxmlStateMachine::onExit(
          receiver,
          method));
}

//  QMetaObject::Connection QScxmlStateMachine::connectToEvent(const QString
//      &scxmlEventSpec, const QObject *receiver, const char *method,
//      Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN18QScxmlStateMachine14connectToEventERK7QStringPK7QObjectPKcN2Qt14ConnectionTypeE(
    QScxmlStateMachine *self,
    const QString *scxmlEventSpec,
    const QObject *receiver,
    const char *method,
    Qt::ConnectionType type) {
  return new QMetaObject::Connection(
      self->connectToEvent(
          *scxmlEventSpec,
          receiver,
          method,
          type));
}

//  void QScxmlStateMachine::submitEvent(QScxmlEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine11submitEventEP11QScxmlEvent(
    QScxmlStateMachine *self,
    QScxmlEvent *event) {
  self->submitEvent(event);
}

//  void QScxmlStateMachine::submitEvent(const QString &eventName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine11submitEventERK7QString(
    QScxmlStateMachine *self,
    const QString *eventName) {
  self->submitEvent(*eventName);
}

//  void QScxmlStateMachine::submitEvent(const QString &eventName, const
//      QVariant &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine11submitEventERK7QStringRK8QVariant(
    QScxmlStateMachine *self,
    const QString *eventName,
    const QVariant *data) {
  self->submitEvent(*eventName, *data);
}

//  void QScxmlStateMachine::cancelDelayedEvent(const QString &sendId)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine18cancelDelayedEventERK7QString(
    QScxmlStateMachine *self,
    const QString *sendId) {
  self->cancelDelayedEvent(*sendId);
}

//  bool QScxmlStateMachine::isDispatchableTarget(const QString &target)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlStateMachine20isDispatchableTargetERK7QString(
    const QScxmlStateMachine *self,
    const QString *target) {
  return self->isDispatchableTarget(*target);
}

//  QList<QScxmlInvokableService *> QScxmlStateMachine::invokedServices()
//      const
extern "C" Q_DECL_EXPORT
QList<QScxmlInvokableService *> *ritual_ZNK18QScxmlStateMachine15invokedServicesEv(
    const QScxmlStateMachine *self) {
  return new QList<QScxmlInvokableService *>(self->invokedServices());
}

//  QBindable<QList<QScxmlInvokableService *>>
//      QScxmlStateMachine::bindableInvokedServices()
extern "C" Q_DECL_EXPORT
QBindable<QList<QScxmlInvokableService *>> *ritual_ZN18QScxmlStateMachine23bindableInvokedServicesEv(
    QScxmlStateMachine *self) {
  return new QBindable<QList<QScxmlInvokableService *>>(
      self->bindableInvokedServices());
}

//  QScxmlTableData *QScxmlStateMachine::tableData() const
extern "C" Q_DECL_EXPORT
QScxmlTableData *ritual_ZNK18QScxmlStateMachine9tableDataEv(
    const QScxmlStateMachine *self) {
  return self->tableData();
}

//  void QScxmlStateMachine::setTableData(QScxmlTableData *tableData)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine12setTableDataEP15QScxmlTableData(
    QScxmlStateMachine *self,
    QScxmlTableData *tableData) {
  self->setTableData(tableData);
}

//  QBindable<QScxmlTableData *> QScxmlStateMachine::bindableTableData()
extern "C" Q_DECL_EXPORT
QBindable<QScxmlTableData *> *ritual_ZN18QScxmlStateMachine17bindableTableDataEv(
    QScxmlStateMachine *self) {
  return new QBindable<QScxmlTableData *>(self->bindableTableData());
}

//  void QScxmlStateMachine::runningChanged(bool running)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine14runningChangedEb(
    QScxmlStateMachine *self,
    bool running) {
  self->runningChanged(running);
}

//  void QScxmlStateMachine::invokedServicesChanged(const
//      QList<QScxmlInvokableService *> &invokedServices)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine22invokedServicesChangedERK5QListIP22QScxmlInvokableServiceE(
    QScxmlStateMachine *self,
    const QList<QScxmlInvokableService *> *invokedServices) {
  self->invokedServicesChanged(*invokedServices);
}

//  void QScxmlStateMachine::log(const QString &label, const QString &msg)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine3logERK7QStringS2_(
    QScxmlStateMachine *self,
    const QString *label,
    const QString *msg) {
  self->log(*label, *msg);
}

//  void QScxmlStateMachine::reachedStableState()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine18reachedStableStateEv(
    QScxmlStateMachine *self) {
  self->reachedStableState();
}

//  void QScxmlStateMachine::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine8finishedEv(QScxmlStateMachine *self) {
  self->finished();
}

//  void QScxmlStateMachine::dataModelChanged(QScxmlDataModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine16dataModelChangedEP15QScxmlDataModel(
    QScxmlStateMachine *self,
    QScxmlDataModel *model) {
  self->dataModelChanged(model);
}

//  void QScxmlStateMachine::initialValuesChanged(const QVariantMap
//      &initialValues)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine20initialValuesChangedERK4QMapI7QString8QVariantE(
    QScxmlStateMachine *self,
    const QMap<QString, QVariant> *initialValues) {
  self->initialValuesChanged(*initialValues);
}

//  void QScxmlStateMachine::initializedChanged(bool initialized)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine18initializedChangedEb(
    QScxmlStateMachine *self,
    bool initialized) {
  self->initializedChanged(initialized);
}

//  void QScxmlStateMachine::loaderChanged(QScxmlCompiler::Loader *loader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine13loaderChangedEPN14QScxmlCompiler6LoaderE(
    QScxmlStateMachine *self,
    QScxmlCompiler::Loader *loader) {
  self->loaderChanged(loader);
}

//  void QScxmlStateMachine::tableDataChanged(QScxmlTableData *tableData)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine16tableDataChangedEP15QScxmlTableData(
    QScxmlStateMachine *self,
    QScxmlTableData *tableData) {
  self->tableDataChanged(tableData);
}

//  void QScxmlStateMachine::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine5startEv(QScxmlStateMachine *self) {
  self->start();
}

//  void QScxmlStateMachine::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QScxmlStateMachine4stopEv(QScxmlStateMachine *self) {
  self->stop();
}

//  bool QScxmlStateMachine::init()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QScxmlStateMachine4initEv(QScxmlStateMachine *self) {
  return self->init();
}

//  bool QScxmlStateMachine::isActive(int stateIndex) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QScxmlStateMachine8isActiveEi(
    const QScxmlStateMachine *self,
    int stateIndex) {
  return self->isActive(stateIndex);
}

//  a Python function taken by a CuteQScxmlStateMachine, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlStateMachine(
    QScxmlStateMachine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlStateMachine *>(self)->take(key, call);
}

//  the method list moc wrote for QScxmlStateMachine, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScxmlStateMachine() {
  return &QScxmlStateMachine::staticMetaObject;
}

//  a QBindable<bool> a ritual of QScxmlStateMachine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachine__QBindable_bool(QBindable<bool> *self) {
  delete self;
}

//  a QBindable<QScxmlDataModel *> a ritual of QScxmlStateMachine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachine__QBindable_QScxmlDataModel(
    QBindable<QScxmlDataModel *> *self) {
  delete self;
}

//  a QBindable<QScxmlCompiler::Loader *> a ritual of QScxmlStateMachine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachine__QBindable_QScxmlCompiler_Loader(
    QBindable<QScxmlCompiler::Loader *> *self) {
  delete self;
}

//  a QBindable<QVariantMap> a ritual of QScxmlStateMachine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachine__QBindable_QVariantMap(
    QBindable<QVariantMap> *self) {
  delete self;
}

//  a std::function<void (bool)> a ritual of QScxmlStateMachine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachine__std_function_void_bool(
    std::function<void (bool)> *self) {
  delete self;
}

//  a QBindable<QList<QScxmlInvokableService *>> a ritual of
//      QScxmlStateMachine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachine__QBindable_QList_QScxmlInvokableService(
    QBindable<QList<QScxmlInvokableService *>> *self) {
  delete self;
}

//  a QBindable<QScxmlTableData *> a ritual of QScxmlStateMachine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScxmlStateMachine__QBindable_QScxmlTableData(
    QBindable<QScxmlTableData *> *self) {
  delete self;
}

//  Qt's template 'QMetaObject::Connection
//  QScxmlStateMachine::connectToState(const QString &scxmlStateName, const
//  QObject *context, Functor &&functor, Qt::ConnectionType type)' with a
//  functor calling 'call' with 'key' and whether the state is entered; by
//  hand on 2026-12-17 (the ledger's P162). 'drop' is called with 'key' when
//  the last copy of the functor goes.
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_cute_scxml_connect_to_state(
    QScxmlStateMachine *self,
    const QString *scxmlStateName,
    const QObject *context,
    void (*call)(void *, bool),
    void (*drop)(void *),
    void *key,
    Qt::ConnectionType type) {
  std::shared_ptr<void> held(key, drop);
  return new QMetaObject::Connection(self->connectToState(
      *scxmlStateName, context,
      [call, held](bool entering) { call(held.get(), entering); }, type));
}

//  Qt's template 'QMetaObject::Connection
//  QScxmlStateMachine::connectToEvent(const QString &scxmlEventSpec, const
//  QObject *context, Functor &&functor, Qt::ConnectionType type)', as the
//  one above, its functor handed the event; by hand on 2026-12-17
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_cute_scxml_connect_to_event(
    QScxmlStateMachine *self,
    const QString *scxmlEventSpec,
    const QObject *context,
    void (*call)(void *, const QScxmlEvent *),
    void (*drop)(void *),
    void *key,
    Qt::ConnectionType type) {
  std::shared_ptr<void> held(key, drop);
  return new QMetaObject::Connection(self->connectToEvent(
      *scxmlEventSpec, context,
      [call, held](const QScxmlEvent &event) { call(held.get(), &event); },
      type));
}
