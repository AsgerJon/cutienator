//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdnd_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdnd_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QPointer>
#include <QtGui/QDrag>

//  A QDragManager that Python can take functions over in. Every QDragManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDragManagerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDragManagerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDragManagerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDragManagerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDragManagerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDragManagerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDragManagerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDragManager : public QDragManager {
public:
  using QDragManager::QDragManager;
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
      CuteQDragManagerCall0 call = reinterpret_cast<CuteQDragManagerCall0>(taken[0]);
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
      CuteQDragManagerCall1 call = reinterpret_cast<CuteQDragManagerCall1>(taken[1]);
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
      CuteQDragManagerCall2 call = reinterpret_cast<CuteQDragManagerCall2>(taken[2]);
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
      CuteQDragManagerCall3 call = reinterpret_cast<CuteQDragManagerCall3>(taken[3]);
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
      CuteQDragManagerCall4 call = reinterpret_cast<CuteQDragManagerCall4>(taken[4]);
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
      CuteQDragManagerCall5 call = reinterpret_cast<CuteQDragManagerCall5>(taken[5]);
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
      CuteQDragManagerCall6 call = reinterpret_cast<CuteQDragManagerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QDragManager::metaObject();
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
    return QDragManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDragManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QDragManager10metaObjectEv(
    const QDragManager *self) {
  return self->metaObject();
}

//  void *QDragManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QDragManager11qt_metacastEPKc(
    QDragManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDragManager::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QDragManager11qt_metacallEN11QMetaObject4CallEiPPv(
    QDragManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDragManager::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QDragManager2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDragManager::tr(s, c, n));
}

//  QDragManager::QDragManager()
extern "C" Q_DECL_EXPORT
QDragManager *ritual_ZN12QDragManagerC1Ev() {
  return new CuteQDragManager();
}

//  QDragManager::~QDragManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDragManagerD1Ev(QDragManager *self) {
  delete self;
}

//  QDragManager *QDragManager::self()
extern "C" Q_DECL_EXPORT
QDragManager *ritual_ZN12QDragManager4selfEv() {
  return QDragManager::self();
}

//  Qt::DropAction QDragManager::drag(QDrag *a0)
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_ZN12QDragManager4dragEP5QDrag(
    QDragManager *self,
    QDrag *a0) {
  return self->drag(a0);
}

//  void QDragManager::setCurrentTarget(QObject *target, bool dropped)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QDragManager16setCurrentTargetEP7QObjectb(
    QDragManager *self,
    QObject *target,
    bool dropped) {
  self->setCurrentTarget(target, dropped);
}

//  QObject *QDragManager::currentTarget() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK12QDragManager13currentTargetEv(
    const QDragManager *self) {
  return self->currentTarget();
}

//  QPointer<QDrag> QDragManager::object() const
extern "C" Q_DECL_EXPORT
QPointer<QDrag> *ritual_ZNK12QDragManager6objectEv(
    const QDragManager *self) {
  return new QPointer<QDrag>(self->object());
}

//  QObject *QDragManager::source() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK12QDragManager6sourceEv(const QDragManager *self) {
  return self->source();
}

//  a Python function taken by a CuteQDragManager, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDragManager(
    QDragManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDragManager *>(self)->take(key, call);
}

//  the method list moc wrote for QDragManager, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDragManager() {
  return &QDragManager::staticMetaObject;
}

//  a QPointer<QDrag> a ritual of QDragManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDragManager__QPointer_QDrag(QPointer<QDrag> *self) {
  delete self;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)

//  reads the data member QObject * QDragManager::m_currentDropTarget
extern "C" Q_DECL_EXPORT
QObject *ritual_get_12QDragManager19m_currentDropTarget(QDragManager *self) {
  return self->m_currentDropTarget;
}

//  writes the data member QObject * QDragManager::m_currentDropTarget
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragManager19m_currentDropTarget(
    QDragManager *self,
    QObject *value) {
  self->m_currentDropTarget = value;
}

//  reads the data member QPlatformDrag * QDragManager::m_platformDrag
extern "C" Q_DECL_EXPORT
QPlatformDrag *ritual_get_12QDragManager14m_platformDrag(
    QDragManager *self) {
  return self->m_platformDrag;
}

//  writes the data member QPlatformDrag * QDragManager::m_platformDrag
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragManager14m_platformDrag(
    QDragManager *self,
    QPlatformDrag *value) {
  self->m_platformDrag = value;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)

//  reads the data member QPointer<QDrag> QDragManager::m_object
extern "C" Q_DECL_EXPORT
QDrag *ritual_get_12QDragManager8m_object(QDragManager *self) {
  return (self->m_object).data();
}

//  writes the data member QPointer<QDrag> QDragManager::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragManager8m_object(QDragManager *self, QDrag *value) {
  self->m_object = QPointer<QDrag>(value);
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)
