//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qwidgetaction.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtWidgets/qwidgetaction.h>
#include <QtCore/qstring.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QWidgetAction may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWidgetAction : QWidgetAction {
  using QWidgetAction::event;
  using QWidgetAction::eventFilter;
  using QWidgetAction::createWidget;
  using QWidgetAction::deleteWidget;
};

//  A QWidgetAction that Python can take functions over in. Every QWidgetAction
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
typedef bool (*CuteQWidgetActionCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(action)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
typedef bool (*CuteQWidgetActionCall1)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(action)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
typedef void * (*CuteQWidgetActionCall2)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
typedef void (*CuteQWidgetActionCall3)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetActionCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetActionCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetActionCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetActionCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWidgetActionCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWidgetAction : public QWidgetAction {
public:
  using QWidgetAction::QWidgetAction;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN13QWidgetAction12createWidgetEP7QWidget")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN13QWidgetAction12deleteWidgetEP7QWidget")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
  //  bool QWidgetAction::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQWidgetActionCall0 call = reinterpret_cast<CuteQWidgetActionCall0>(taken[0]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QWidgetAction::event(a0);
  }
#endif  // QT_CONFIG(action)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(action)
  //  bool QWidgetAction::eventFilter(QObject *a0, QEvent *a1)
  bool eventFilter(QObject *a0, QEvent *a1) override {
    if (taken[1]) {
      int handled = 0;
      CuteQWidgetActionCall1 call = reinterpret_cast<CuteQWidgetActionCall1>(taken[1]);
      bool given = call(this, a0, a1, &handled);
      if (handled) return given;
    }
    return QWidgetAction::eventFilter(a0, a1);
  }
#endif  // QT_CONFIG(action)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(action)
  //  QWidget *QWidgetAction::createWidget(QWidget *parent)
  QWidget *createWidget(QWidget *parent) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWidgetActionCall2 call = reinterpret_cast<CuteQWidgetActionCall2>(taken[2]);
      void * given = call(this, parent, &handled);
      if (handled) return static_cast<QWidget *>(given);
    }
    return QWidgetAction::createWidget(parent);
  }
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
  //  void QWidgetAction::deleteWidget(QWidget *widget)
  void deleteWidget(QWidget *widget) override {
    if (taken[3]) {
      int handled = 0;
      CuteQWidgetActionCall3 call = reinterpret_cast<CuteQWidgetActionCall3>(taken[3]);
      call(this, widget, &handled);
      if (handled) return;
    }
    QWidgetAction::deleteWidget(widget);
  }
#endif  // QT_CONFIG(action)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWidgetActionCall4 call = reinterpret_cast<CuteQWidgetActionCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQWidgetActionCall5 call = reinterpret_cast<CuteQWidgetActionCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQWidgetActionCall6 call = reinterpret_cast<CuteQWidgetActionCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQWidgetActionCall7 call = reinterpret_cast<CuteQWidgetActionCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQWidgetActionCall8 call = reinterpret_cast<CuteQWidgetActionCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QWidgetAction::metaObject();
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
    return QWidgetAction::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWidgetAction::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QWidgetAction10metaObjectEv(
    const QWidgetAction *self) {
  return self->metaObject();
}

//  void *QWidgetAction::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QWidgetAction11qt_metacastEPKc(
    QWidgetAction *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWidgetAction::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QWidgetAction11qt_metacallEN11QMetaObject4CallEiPPv(
    QWidgetAction *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWidgetAction::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QWidgetAction2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWidgetAction::tr(s, c, n));
}

//  QWidgetActionPrivate *QWidgetAction::d_func()
extern "C" Q_DECL_EXPORT
QWidgetActionPrivate *ritual_ZN13QWidgetAction6d_funcEv(
    QWidgetAction *self) {
  return self->d_func();
}

//  const QWidgetActionPrivate *QWidgetAction::d_func() const
extern "C" Q_DECL_EXPORT
const QWidgetActionPrivate *ritual_ZNK13QWidgetAction6d_funcEv(
    const QWidgetAction *self) {
  return self->d_func();
}

//  QWidgetAction::QWidgetAction(QObject *parent)
extern "C" Q_DECL_EXPORT
QWidgetAction *ritual_ZN13QWidgetActionC1EP7QObject(QObject *parent) {
  return new CuteQWidgetAction(parent);
}

//  QWidgetAction::~QWidgetAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWidgetActionD1Ev(QWidgetAction *self) {
  delete self;
}

//  void QWidgetAction::setDefaultWidget(QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWidgetAction16setDefaultWidgetEP7QWidget(
    QWidgetAction *self,
    QWidget *w) {
  self->setDefaultWidget(w);
}

//  QWidget *QWidgetAction::defaultWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK13QWidgetAction13defaultWidgetEv(
    const QWidgetAction *self) {
  return self->defaultWidget();
}

//  QWidget *QWidgetAction::requestWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN13QWidgetAction13requestWidgetEP7QWidget(
    QWidgetAction *self,
    QWidget *parent) {
  return self->requestWidget(parent);
}

//  void QWidgetAction::releaseWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWidgetAction13releaseWidgetEP7QWidget(
    QWidgetAction *self,
    QWidget *widget) {
  self->releaseWidget(widget);
}

//  bool QWidgetAction::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QWidgetAction5eventEP6QEvent(
    QWidgetAction *self,
    QEvent *a0) {
  return self->event(a0);
}

//  bool QWidgetAction::eventFilter(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QWidgetAction11eventFilterEP7QObjectP6QEvent(
    QWidgetAction *self,
    QObject *a0,
    QEvent *a1) {
  return self->eventFilter(a0, a1);
}

//  QWidget *QWidgetAction::createWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN13QWidgetAction12createWidgetEP7QWidget(
    QWidgetAction *self,
    QWidget *parent) {
  return self->createWidget(parent);
}

//  void QWidgetAction::deleteWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWidgetAction12deleteWidgetEP7QWidget(
    QWidgetAction *self,
    QWidget *widget) {
  self->deleteWidget(widget);
}

//  QList<QWidget *> QWidgetAction::createdWidgets() const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK13QWidgetAction14createdWidgetsEv(
    const QWidgetAction *self) {
  return new QList<QWidget *>(self->createdWidgets());
}

//  a Python function taken by a CuteQWidgetAction, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWidgetAction(
    QWidgetAction *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWidgetAction *>(self)->take(key, call);
}

//  the method list moc wrote for QWidgetAction, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWidgetAction() {
  return &QWidgetAction::staticMetaObject;
}

//  bool QWidgetAction::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QWidgetAction5eventEP6QEvent(
    QWidgetAction *self,
    QEvent *a0) {
  return static_cast<OwnQWidgetAction *>(self)->OwnQWidgetAction::event(a0);
}

//  bool QWidgetAction::eventFilter(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QWidgetAction11eventFilterEP7QObjectP6QEvent(
    QWidgetAction *self,
    QObject *a0,
    QEvent *a1) {
  return static_cast<OwnQWidgetAction *>(self)->OwnQWidgetAction::eventFilter(
      a0,
      a1);
}

//  QWidget *QWidgetAction::createWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZN13QWidgetAction12createWidgetEP7QWidget(
    QWidgetAction *self,
    QWidget *parent) {
  return static_cast<OwnQWidgetAction *>(self)->OwnQWidgetAction::createWidget(
      parent);
}

//  void QWidgetAction::deleteWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWidgetAction12deleteWidgetEP7QWidget(
    QWidgetAction *self,
    QWidget *widget) {
  static_cast<OwnQWidgetAction *>(self)->OwnQWidgetAction::deleteWidget(
      widget);
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)
