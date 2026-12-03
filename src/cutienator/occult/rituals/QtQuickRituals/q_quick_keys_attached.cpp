//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtQuick/QQuickItem>

//  A QQuickKeysAttached that Python can take functions over in. Every QQuickKeysAttached
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickKeysAttachedCall0)(const void *, int *);
typedef void (*CuteQQuickKeysAttachedCall1)(const void *, QKeyEvent *, bool, int *);
typedef void (*CuteQQuickKeysAttachedCall2)(const void *, QKeyEvent *, bool, int *);
#if QT_CONFIG(im)
typedef void (*CuteQQuickKeysAttachedCall3)(const void *, QInputMethodEvent *, bool, int *);
#endif  // QT_CONFIG(im)
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQQuickKeysAttachedCall4)(const void *, int, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQQuickKeysAttachedCall5)(const void *, QKeyEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickKeysAttachedCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickKeysAttachedCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickKeysAttachedCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickKeysAttachedCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickKeysAttachedCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickKeysAttachedCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickKeysAttachedCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickKeysAttached : public QQuickKeysAttached {
public:
  using QQuickKeysAttached::QQuickKeysAttached;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QQuickItemKeyFilter17componentCompleteEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQuickItemKeyFilter10keyPressedEP9QKeyEventb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQuickItemKeyFilter11keyReleasedEP9QKeyEventb")) {
      taken[2] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN19QQuickItemKeyFilter16inputMethodEventEP17QInputMethodEventb")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK19QQuickItemKeyFilter16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN19QQuickItemKeyFilter21shortcutOverrideEventEP9QKeyEvent")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuickKeysAttached::componentComplete()
  void componentComplete() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall0 call = reinterpret_cast<CuteQQuickKeysAttachedCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickKeysAttached::componentComplete();
  }

  //  void QQuickKeysAttached::keyPressed(QKeyEvent *event, bool post)
  void keyPressed(QKeyEvent *event, bool post) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall1 call = reinterpret_cast<CuteQQuickKeysAttachedCall1>(taken[1]);
      call(this, event, post, &handled);
      if (handled) return;
    }
    QQuickKeysAttached::keyPressed(event, post);
  }

  //  void QQuickKeysAttached::keyReleased(QKeyEvent *event, bool post)
  void keyReleased(QKeyEvent *event, bool post) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall2 call = reinterpret_cast<CuteQQuickKeysAttachedCall2>(taken[2]);
      call(this, event, post, &handled);
      if (handled) return;
    }
    QQuickKeysAttached::keyReleased(event, post);
  }

#if QT_CONFIG(im)
  //  void QQuickKeysAttached::inputMethodEvent(QInputMethodEvent *a0, bool
  //      post)
  void inputMethodEvent(QInputMethodEvent *a0, bool post) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall3 call = reinterpret_cast<CuteQQuickKeysAttachedCall3>(taken[3]);
      call(this, a0, post, &handled);
      if (handled) return;
    }
    QQuickKeysAttached::inputMethodEvent(a0, post);
  }
#endif  // QT_CONFIG(im)

#if QT_CONFIG(im)
  //  QVariant QQuickKeysAttached::inputMethodQuery(Qt::InputMethodQuery
  //      query) const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall4 call = reinterpret_cast<CuteQQuickKeysAttachedCall4>(taken[4]);
      const QVariant * given = call(this, static_cast<int>(query), &handled);
      if (handled && given) return *given;
    }
    return QQuickKeysAttached::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickKeysAttached::shortcutOverrideEvent(QKeyEvent *event)
  void shortcutOverrideEvent(QKeyEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall5 call = reinterpret_cast<CuteQQuickKeysAttachedCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickKeysAttached::shortcutOverrideEvent(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall6 call = reinterpret_cast<CuteQQuickKeysAttachedCall6>(taken[6]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall7 call = reinterpret_cast<CuteQQuickKeysAttachedCall7>(taken[7]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall8 call = reinterpret_cast<CuteQQuickKeysAttachedCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall9 call = reinterpret_cast<CuteQQuickKeysAttachedCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall10 call = reinterpret_cast<CuteQQuickKeysAttachedCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall11 call = reinterpret_cast<CuteQQuickKeysAttachedCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickKeysAttachedCall12 call = reinterpret_cast<CuteQQuickKeysAttachedCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickKeysAttached::metaObject();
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
    return QQuickKeysAttached::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickKeysAttached::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QQuickKeysAttached10metaObjectEv(
    const QQuickKeysAttached *self) {
  return self->metaObject();
}

//  void *QQuickKeysAttached::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QQuickKeysAttached11qt_metacastEPKc(
    QQuickKeysAttached *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickKeysAttached::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQuickKeysAttached11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickKeysAttached *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickKeysAttached::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQuickKeysAttached2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickKeysAttached::tr(s, c, n));
}

//  QQuickKeysAttachedPrivate *QQuickKeysAttached::d_func()
extern "C" Q_DECL_EXPORT
QQuickKeysAttachedPrivate *ritual_ZN18QQuickKeysAttached6d_funcEv(
    QQuickKeysAttached *self) {
  return self->d_func();
}

//  const QQuickKeysAttachedPrivate *QQuickKeysAttached::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickKeysAttachedPrivate *ritual_ZNK18QQuickKeysAttached6d_funcEv(
    const QQuickKeysAttached *self) {
  return self->d_func();
}

//  void QQuickKeysAttached::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached24qt_qmlMarker_uncreatableEv(
    QQuickKeysAttached *self) {
  self->qt_qmlMarker_uncreatable();
}

//  void QQuickKeysAttached::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached21qt_qmlMarker_attachedEv(
    QQuickKeysAttached *self) {
  self->qt_qmlMarker_attached();
}

//  QQuickKeysAttached::QQuickKeysAttached(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickKeysAttached *ritual_ZN18QQuickKeysAttachedC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickKeysAttached(parent);
}

//  QQuickKeysAttached::~QQuickKeysAttached()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttachedD1Ev(QQuickKeysAttached *self) {
  delete self;
}

//  bool QQuickKeysAttached::enabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickKeysAttached7enabledEv(
    const QQuickKeysAttached *self) {
  return self->enabled();
}

//  void QQuickKeysAttached::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached10setEnabledEb(
    QQuickKeysAttached *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  Priority QQuickKeysAttached::priority() const
extern "C" Q_DECL_EXPORT
QQuickKeysAttached::Priority ritual_ZNK18QQuickKeysAttached8priorityEv(
    const QQuickKeysAttached *self) {
  return self->priority();
}

//  void QQuickKeysAttached::setPriority(Priority a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11setPriorityENS_8PriorityE(
    QQuickKeysAttached *self,
    QQuickKeysAttached::Priority a0) {
  self->setPriority(a0);
}

//  QQmlListProperty<QQuickItem> QQuickKeysAttached::forwardTo()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickItem> *ritual_ZN18QQuickKeysAttached9forwardToEv(
    QQuickKeysAttached *self) {
  return new QQmlListProperty<QQuickItem>(self->forwardTo());
}

//  void QQuickKeysAttached::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached17componentCompleteEv(
    QQuickKeysAttached *self) {
  self->componentComplete();
}

//  QQuickKeysAttached *QQuickKeysAttached::qmlAttachedProperties(QObject
//      *a0)
extern "C" Q_DECL_EXPORT
QQuickKeysAttached *ritual_ZN18QQuickKeysAttached21qmlAttachedPropertiesEP7QObject(
    QObject *a0) {
  return QQuickKeysAttached::qmlAttachedProperties(a0);
}

//  void QQuickKeysAttached::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached14enabledChangedEv(
    QQuickKeysAttached *self) {
  self->enabledChanged();
}

//  void QQuickKeysAttached::priorityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached15priorityChangedEv(
    QQuickKeysAttached *self) {
  self->priorityChanged();
}

//  void QQuickKeysAttached::pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached7pressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->pressed(event);
}

//  void QQuickKeysAttached::released(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached8releasedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->released(event);
}

//  void QQuickKeysAttached::shortcutOverride(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached16shortcutOverrideEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->shortcutOverride(event);
}

//  void QQuickKeysAttached::digit0Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit0PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit0Pressed(event);
}

//  void QQuickKeysAttached::digit1Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit1PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit1Pressed(event);
}

//  void QQuickKeysAttached::digit2Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit2PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit2Pressed(event);
}

//  void QQuickKeysAttached::digit3Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit3PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit3Pressed(event);
}

//  void QQuickKeysAttached::digit4Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit4PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit4Pressed(event);
}

//  void QQuickKeysAttached::digit5Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit5PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit5Pressed(event);
}

//  void QQuickKeysAttached::digit6Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit6PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit6Pressed(event);
}

//  void QQuickKeysAttached::digit7Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit7PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit7Pressed(event);
}

//  void QQuickKeysAttached::digit8Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit8PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit8Pressed(event);
}

//  void QQuickKeysAttached::digit9Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13digit9PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->digit9Pressed(event);
}

//  void QQuickKeysAttached::leftPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11leftPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->leftPressed(event);
}

//  void QQuickKeysAttached::rightPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached12rightPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->rightPressed(event);
}

//  void QQuickKeysAttached::upPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached9upPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->upPressed(event);
}

//  void QQuickKeysAttached::downPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11downPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->downPressed(event);
}

//  void QQuickKeysAttached::tabPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached10tabPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->tabPressed(event);
}

//  void QQuickKeysAttached::backtabPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached14backtabPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->backtabPressed(event);
}

//  void QQuickKeysAttached::asteriskPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached15asteriskPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->asteriskPressed(event);
}

//  void QQuickKeysAttached::numberSignPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached17numberSignPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->numberSignPressed(event);
}

//  void QQuickKeysAttached::escapePressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13escapePressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->escapePressed(event);
}

//  void QQuickKeysAttached::returnPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13returnPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->returnPressed(event);
}

//  void QQuickKeysAttached::enterPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached12enterPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->enterPressed(event);
}

//  void QQuickKeysAttached::deletePressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13deletePressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->deletePressed(event);
}

//  void QQuickKeysAttached::spacePressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached12spacePressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->spacePressed(event);
}

//  void QQuickKeysAttached::backPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11backPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->backPressed(event);
}

//  void QQuickKeysAttached::cancelPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13cancelPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->cancelPressed(event);
}

//  void QQuickKeysAttached::selectPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13selectPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->selectPressed(event);
}

//  void QQuickKeysAttached::yesPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached10yesPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->yesPressed(event);
}

//  void QQuickKeysAttached::noPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached9noPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->noPressed(event);
}

//  void QQuickKeysAttached::context1Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached15context1PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->context1Pressed(event);
}

//  void QQuickKeysAttached::context2Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached15context2PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->context2Pressed(event);
}

//  void QQuickKeysAttached::context3Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached15context3PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->context3Pressed(event);
}

//  void QQuickKeysAttached::context4Pressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached15context4PressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->context4Pressed(event);
}

//  void QQuickKeysAttached::callPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11callPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->callPressed(event);
}

//  void QQuickKeysAttached::hangupPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached13hangupPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->hangupPressed(event);
}

//  void QQuickKeysAttached::flipPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11flipPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->flipPressed(event);
}

//  void QQuickKeysAttached::menuPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11menuPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->menuPressed(event);
}

//  void QQuickKeysAttached::volumeUpPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached15volumeUpPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->volumeUpPressed(event);
}

//  void QQuickKeysAttached::volumeDownPressed(QQuickKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached17volumeDownPressedEP14QQuickKeyEvent(
    QQuickKeysAttached *self,
    QQuickKeyEvent *event) {
  self->volumeDownPressed(event);
}

//  void QQuickKeysAttached::keyPressed(QKeyEvent *event, bool post)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached10keyPressedEP9QKeyEventb(
    QQuickKeysAttached *self,
    QKeyEvent *event,
    bool post) {
  self->keyPressed(event, post);
}

//  void QQuickKeysAttached::keyReleased(QKeyEvent *event, bool post)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached11keyReleasedEP9QKeyEventb(
    QQuickKeysAttached *self,
    QKeyEvent *event,
    bool post) {
  self->keyReleased(event, post);
}

#if QT_CONFIG(im)
//  void QQuickKeysAttached::inputMethodEvent(QInputMethodEvent *a0, bool
//      post)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached16inputMethodEventEP17QInputMethodEventb(
    QQuickKeysAttached *self,
    QInputMethodEvent *a0,
    bool post) {
  self->inputMethodEvent(a0, post);
}
#endif  // QT_CONFIG(im)

#if QT_CONFIG(im)
//  QVariant QQuickKeysAttached::inputMethodQuery(Qt::InputMethodQuery query)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QQuickKeysAttached16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QQuickKeysAttached *self,
    Qt::InputMethodQuery query) {
  return new QVariant(self->inputMethodQuery(query));
}
#endif  // QT_CONFIG(im)

//  void QQuickKeysAttached::shortcutOverrideEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickKeysAttached21shortcutOverrideEventEP9QKeyEvent(
    QQuickKeysAttached *self,
    QKeyEvent *event) {
  self->shortcutOverrideEvent(event);
}

//  QByteArray QQuickKeysAttached::keyToSignal(int key)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QQuickKeysAttached11keyToSignalEi(int key) {
  return new QByteArray(QQuickKeysAttached::keyToSignal(key));
}

//  bool QQuickKeysAttached::isConnected(const char *signalName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickKeysAttached11isConnectedEPKc(
    const QQuickKeysAttached *self,
    const char *signalName) {
  return self->isConnected(signalName);
}

//  QQuickKeysAttached as the QQuickItemKeyFilter it is built on
extern "C" Q_DECL_EXPORT
QQuickItemKeyFilter *ritual_cast_QQuickKeysAttached_QQuickItemKeyFilter(
    QQuickKeysAttached *self) {
  return static_cast<QQuickItemKeyFilter *>(self);
}

//  a Python function taken by a CuteQQuickKeysAttached, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickKeysAttached(
    QQuickKeysAttached *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickKeysAttached *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickKeysAttached, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickKeysAttached() {
  return &QQuickKeysAttached::staticMetaObject;
}

//  void QQuickKeysAttached::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQuickKeysAttached17componentCompleteEv(
    QQuickKeysAttached *self) {
  self->QQuickKeysAttached::componentComplete();
}

//  void QQuickKeysAttached::keyPressed(QKeyEvent *event, bool post)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQuickKeysAttached10keyPressedEP9QKeyEventb(
    QQuickKeysAttached *self,
    QKeyEvent *event,
    bool post) {
  self->QQuickKeysAttached::keyPressed(event, post);
}

//  void QQuickKeysAttached::keyReleased(QKeyEvent *event, bool post)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQuickKeysAttached11keyReleasedEP9QKeyEventb(
    QQuickKeysAttached *self,
    QKeyEvent *event,
    bool post) {
  self->QQuickKeysAttached::keyReleased(event, post);
}

#if QT_CONFIG(im)
//  void QQuickKeysAttached::inputMethodEvent(QInputMethodEvent *a0, bool
//      post)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQuickKeysAttached16inputMethodEventEP17QInputMethodEventb(
    QQuickKeysAttached *self,
    QInputMethodEvent *a0,
    bool post) {
  self->QQuickKeysAttached::inputMethodEvent(a0, post);
}
#endif  // QT_CONFIG(im)

#if QT_CONFIG(im)
//  QVariant QQuickKeysAttached::inputMethodQuery(Qt::InputMethodQuery query)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK18QQuickKeysAttached16inputMethodQueryEN2Qt16InputMethodQueryE(
    const QQuickKeysAttached *self,
    Qt::InputMethodQuery query) {
  return new QVariant(self->QQuickKeysAttached::inputMethodQuery(query));
}
#endif  // QT_CONFIG(im)

//  void QQuickKeysAttached::shortcutOverrideEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQuickKeysAttached21shortcutOverrideEventEP9QKeyEvent(
    QQuickKeysAttached *self,
    QKeyEvent *event) {
  self->QQuickKeysAttached::shortcutOverrideEvent(event);
}

//  a QQmlListProperty<QQuickItem> a ritual of QQuickKeysAttached gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickKeysAttached__QQmlListProperty_QQuickItem(
    QQmlListProperty<QQuickItem> *self) {
  delete self;
}
