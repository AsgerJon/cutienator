//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickactiongroup_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickactiongroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>

//  A QQuickActionGroup that Python can take functions over in. Every QQuickActionGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickActionGroupCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickActionGroupCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickActionGroupCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickActionGroupCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickActionGroupCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickActionGroupCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickActionGroupCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickActionGroup : public QQuickActionGroup {
public:
  using QQuickActionGroup::QQuickActionGroup;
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
      CuteQQuickActionGroupCall0 call = reinterpret_cast<CuteQQuickActionGroupCall0>(taken[0]);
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
      CuteQQuickActionGroupCall1 call = reinterpret_cast<CuteQQuickActionGroupCall1>(taken[1]);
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
      CuteQQuickActionGroupCall2 call = reinterpret_cast<CuteQQuickActionGroupCall2>(taken[2]);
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
      CuteQQuickActionGroupCall3 call = reinterpret_cast<CuteQQuickActionGroupCall3>(taken[3]);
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
      CuteQQuickActionGroupCall4 call = reinterpret_cast<CuteQQuickActionGroupCall4>(taken[4]);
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
      CuteQQuickActionGroupCall5 call = reinterpret_cast<CuteQQuickActionGroupCall5>(taken[5]);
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
      CuteQQuickActionGroupCall6 call = reinterpret_cast<CuteQQuickActionGroupCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickActionGroup::metaObject();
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
    return QQuickActionGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickActionGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuickActionGroup10metaObjectEv(
    const QQuickActionGroup *self) {
  return self->metaObject();
}

//  void *QQuickActionGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuickActionGroup11qt_metacastEPKc(
    QQuickActionGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickActionGroup::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuickActionGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickActionGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickActionGroup::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickActionGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickActionGroup::tr(s, c, n));
}

//  void QQuickActionGroup::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup21qt_qmlMarker_attachedEv(
    QQuickActionGroup *self) {
  self->qt_qmlMarker_attached();
}

//  QQuickActionGroup::QQuickActionGroup(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickActionGroup *ritual_ZN17QQuickActionGroupC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickActionGroup(parent);
}

//  QQuickActionGroup::~QQuickActionGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroupD1Ev(QQuickActionGroup *self) {
  delete self;
}

//  QQuickActionGroupAttached
//      *QQuickActionGroup::qmlAttachedProperties(QObject *object)
extern "C" Q_DECL_EXPORT
QQuickActionGroupAttached *ritual_ZN17QQuickActionGroup21qmlAttachedPropertiesEP7QObject(
    QObject *object) {
  return QQuickActionGroup::qmlAttachedProperties(object);
}

//  QQuickAction *QQuickActionGroup::checkedAction() const
extern "C" Q_DECL_EXPORT
QQuickAction *ritual_ZNK17QQuickActionGroup13checkedActionEv(
    const QQuickActionGroup *self) {
  return self->checkedAction();
}

//  void QQuickActionGroup::setCheckedAction(QQuickAction *checkedAction)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup16setCheckedActionEP12QQuickAction(
    QQuickActionGroup *self,
    QQuickAction *checkedAction) {
  self->setCheckedAction(checkedAction);
}

//  QQmlListProperty<QQuickAction> QQuickActionGroup::actions()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickAction> *ritual_ZN17QQuickActionGroup7actionsEv(
    QQuickActionGroup *self) {
  return new QQmlListProperty<QQuickAction>(self->actions());
}

//  bool QQuickActionGroup::isExclusive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickActionGroup11isExclusiveEv(
    const QQuickActionGroup *self) {
  return self->isExclusive();
}

//  void QQuickActionGroup::setExclusive(bool exclusive)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup12setExclusiveEb(
    QQuickActionGroup *self,
    bool exclusive) {
  self->setExclusive(exclusive);
}

//  bool QQuickActionGroup::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickActionGroup9isEnabledEv(
    const QQuickActionGroup *self) {
  return self->isEnabled();
}

//  void QQuickActionGroup::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup10setEnabledEb(
    QQuickActionGroup *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  void QQuickActionGroup::addAction(QQuickAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup9addActionEP12QQuickAction(
    QQuickActionGroup *self,
    QQuickAction *action) {
  self->addAction(action);
}

//  void QQuickActionGroup::removeAction(QQuickAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup12removeActionEP12QQuickAction(
    QQuickActionGroup *self,
    QQuickAction *action) {
  self->removeAction(action);
}

//  void QQuickActionGroup::checkedActionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup20checkedActionChangedEv(
    QQuickActionGroup *self) {
  self->checkedActionChanged();
}

//  void QQuickActionGroup::actionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup14actionsChangedEv(
    QQuickActionGroup *self) {
  self->actionsChanged();
}

//  void QQuickActionGroup::exclusiveChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup16exclusiveChangedEv(
    QQuickActionGroup *self) {
  self->exclusiveChanged();
}

//  void QQuickActionGroup::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup14enabledChangedEv(
    QQuickActionGroup *self) {
  self->enabledChanged();
}

//  void QQuickActionGroup::triggered(QQuickAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickActionGroup9triggeredEP12QQuickAction(
    QQuickActionGroup *self,
    QQuickAction *action) {
  self->triggered(action);
}

//  QQuickActionGroupPrivate *QQuickActionGroup::d_func()
extern "C" Q_DECL_EXPORT
QQuickActionGroupPrivate *ritual_ZN17QQuickActionGroup6d_funcEv(
    QQuickActionGroup *self) {
  return self->d_func();
}

//  const QQuickActionGroupPrivate *QQuickActionGroup::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickActionGroupPrivate *ritual_ZNK17QQuickActionGroup6d_funcEv(
    const QQuickActionGroup *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQQuickActionGroup, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickActionGroup(
    QQuickActionGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickActionGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickActionGroup, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickActionGroup() {
  return &QQuickActionGroup::staticMetaObject;
}

//  a QQmlListProperty<QQuickAction> a ritual of QQuickActionGroup gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickActionGroup__QQmlListProperty_QQuickAction(
    QQmlListProperty<QQuickAction> *self) {
  delete self;
}
