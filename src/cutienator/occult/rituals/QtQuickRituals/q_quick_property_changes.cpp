//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpropertychanges_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickpropertychanges_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QQuickPropertyChanges that Python can take functions over in. Every QQuickPropertyChanges
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QQuickStateAction> * (*CuteQQuickPropertyChangesCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPropertyChangesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPropertyChangesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyChangesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyChangesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyChangesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyChangesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPropertyChangesCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickPropertyChanges : public QQuickPropertyChanges {
public:
  using QQuickPropertyChanges::QQuickPropertyChanges;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QQuickStateOperation7actionsEv")) {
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

  //  ActionList QQuickPropertyChanges::actions()
  QQuickStateOperation::ActionList actions() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall0 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall0>(taken[0]);
      const QList<QQuickStateAction> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickPropertyChanges::actions();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall1 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall2 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall3 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall4 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall5 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall6 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickPropertyChangesCall7 cuteCall = reinterpret_cast<CuteQQuickPropertyChangesCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickPropertyChanges::metaObject();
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
    return QQuickPropertyChanges::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickPropertyChanges::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QQuickPropertyChanges10metaObjectEv(
    const QQuickPropertyChanges *self) {
  return self->metaObject();
}

//  void *QQuickPropertyChanges::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QQuickPropertyChanges11qt_metacastEPKc(
    QQuickPropertyChanges *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPropertyChanges::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuickPropertyChanges11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPropertyChanges *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPropertyChanges::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QQuickPropertyChanges2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPropertyChanges::tr(s, c, n));
}

//  QQuickPropertyChangesPrivate *QQuickPropertyChanges::d_func()
extern "C" Q_DECL_EXPORT
QQuickPropertyChangesPrivate *ritual_ZN21QQuickPropertyChanges6d_funcEv(
    QQuickPropertyChanges *self) {
  return self->d_func();
}

//  const QQuickPropertyChangesPrivate *QQuickPropertyChanges::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickPropertyChangesPrivate *ritual_ZNK21QQuickPropertyChanges6d_funcEv(
    const QQuickPropertyChanges *self) {
  return self->d_func();
}

//  QQuickPropertyChanges::QQuickPropertyChanges()
extern "C" Q_DECL_EXPORT
QQuickPropertyChanges *ritual_ZN21QQuickPropertyChangesC1Ev() {
  return new CuteQQuickPropertyChanges();
}

//  QQuickPropertyChanges::~QQuickPropertyChanges()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChangesD1Ev(QQuickPropertyChanges *self) {
  delete self;
}

//  QObject *QQuickPropertyChanges::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK21QQuickPropertyChanges6objectEv(
    const QQuickPropertyChanges *self) {
  return self->object();
}

//  void QQuickPropertyChanges::setObject(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges9setObjectEP7QObject(
    QQuickPropertyChanges *self,
    QObject *a0) {
  self->setObject(a0);
}

//  bool QQuickPropertyChanges::restoreEntryValues() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickPropertyChanges18restoreEntryValuesEv(
    const QQuickPropertyChanges *self) {
  return self->restoreEntryValues();
}

//  void QQuickPropertyChanges::setRestoreEntryValues(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges21setRestoreEntryValuesEb(
    QQuickPropertyChanges *self,
    bool a0) {
  self->setRestoreEntryValues(a0);
}

//  bool QQuickPropertyChanges::isExplicit() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickPropertyChanges10isExplicitEv(
    const QQuickPropertyChanges *self) {
  return self->isExplicit();
}

//  void QQuickPropertyChanges::setIsExplicit(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges13setIsExplicitEb(
    QQuickPropertyChanges *self,
    bool a0) {
  self->setIsExplicit(a0);
}

//  ActionList QQuickPropertyChanges::actions()
extern "C" Q_DECL_EXPORT
QList<QQuickStateAction> *ritual_ZN21QQuickPropertyChanges7actionsEv(
    QQuickPropertyChanges *self) {
  return new QList<QQuickStateAction>(self->actions());
}

//  bool QQuickPropertyChanges::containsProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickPropertyChanges16containsPropertyERK7QString(
    const QQuickPropertyChanges *self,
    const QString *name) {
  return self->containsProperty(*name);
}

//  bool QQuickPropertyChanges::containsValue(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickPropertyChanges13containsValueERK7QString(
    const QQuickPropertyChanges *self,
    const QString *name) {
  return self->containsValue(*name);
}

//  bool QQuickPropertyChanges::containsExpression(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickPropertyChanges18containsExpressionERK7QString(
    const QQuickPropertyChanges *self,
    const QString *name) {
  return self->containsExpression(*name);
}

//  void QQuickPropertyChanges::changeValue(const QString &name, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges11changeValueERK7QStringRK8QVariant(
    QQuickPropertyChanges *self,
    const QString *name,
    const QVariant *value) {
  self->changeValue(*name, *value);
}

//  void QQuickPropertyChanges::changeExpression(const QString &name, const
//      QString &expression)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges16changeExpressionERK7QStringS2_(
    QQuickPropertyChanges *self,
    const QString *name,
    const QString *expression) {
  self->changeExpression(*name, *expression);
}

//  void QQuickPropertyChanges::removeProperty(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges14removePropertyERK7QString(
    QQuickPropertyChanges *self,
    const QString *name) {
  self->removeProperty(*name);
}

//  QVariant QQuickPropertyChanges::value(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK21QQuickPropertyChanges5valueERK7QString(
    const QQuickPropertyChanges *self,
    const QString *name) {
  return new QVariant(self->value(*name));
}

//  QString QQuickPropertyChanges::expression(const QString &name) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQuickPropertyChanges10expressionERK7QString(
    const QQuickPropertyChanges *self,
    const QString *name) {
  return new QString(self->expression(*name));
}

//  void QQuickPropertyChanges::detachFromState()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges15detachFromStateEv(
    QQuickPropertyChanges *self) {
  self->detachFromState();
}

//  void QQuickPropertyChanges::attachToState()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges13attachToStateEv(
    QQuickPropertyChanges *self) {
  self->attachToState();
}

//  QVariant QQuickPropertyChanges::property(const QString &name) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK21QQuickPropertyChanges8propertyERK7QString(
    const QQuickPropertyChanges *self,
    const QString *name) {
  return new QVariant(self->property(*name));
}

//  void QQuickPropertyChanges::objectChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges13objectChangedEv(
    QQuickPropertyChanges *self) {
  self->objectChanged();
}

//  void QQuickPropertyChanges::restoreEntryValuesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges25restoreEntryValuesChangedEv(
    QQuickPropertyChanges *self) {
  self->restoreEntryValuesChanged();
}

//  void QQuickPropertyChanges::isExplicitChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickPropertyChanges17isExplicitChangedEv(
    QQuickPropertyChanges *self) {
  self->isExplicitChanged();
}

//  a Python function taken by a CuteQQuickPropertyChanges, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPropertyChanges(
    QQuickPropertyChanges *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPropertyChanges *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickPropertyChanges, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickPropertyChanges() {
  return &QQuickPropertyChanges::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  ActionList QQuickPropertyChanges::actions()
extern "C" Q_DECL_EXPORT
QList<QQuickStateAction> *ritual_own_ZN21QQuickPropertyChanges7actionsEv(
    QQuickPropertyChanges *self) {
  return new QList<QQuickStateAction>(
      self->QQuickPropertyChanges::actions());
}
