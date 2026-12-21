//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractformwindowtool.h, Qt 6.12.0. Changes made here are
//  lost, save the rituals at its end, written by hand on 2026-12-21 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtDesigner/abstractformwindowtool.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDesignerFormWindowToolInterface that Python can take functions over in. Every QDesignerFormWindowToolInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQDesignerFormWindowToolInterfaceCall0)(const void *, int *);
typedef void * (*CuteQDesignerFormWindowToolInterfaceCall1)(const void *, int *);
typedef void * (*CuteQDesignerFormWindowToolInterfaceCall2)(const void *, int *);
typedef void * (*CuteQDesignerFormWindowToolInterfaceCall3)(const void *, int *);
typedef void (*CuteQDesignerFormWindowToolInterfaceCall4)(const void *, int *);
typedef void (*CuteQDesignerFormWindowToolInterfaceCall5)(const void *, int *);
typedef void (*CuteQDesignerFormWindowToolInterfaceCall6)(const void *, DomUI *, QWidget *, int *);
typedef void (*CuteQDesignerFormWindowToolInterfaceCall7)(const void *, DomUI *, QWidget *, int *);
typedef bool (*CuteQDesignerFormWindowToolInterfaceCall8)(const void *, QWidget *, QWidget *, QEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerFormWindowToolInterfaceCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerFormWindowToolInterfaceCall10)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowToolInterfaceCall11)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowToolInterfaceCall12)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowToolInterfaceCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowToolInterfaceCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowToolInterfaceCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerFormWindowToolInterface : public QDesignerFormWindowToolInterface {
public:
  using QDesignerFormWindowToolInterface::QDesignerFormWindowToolInterface;
  void *taken[16] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK32QDesignerFormWindowToolInterface4coreEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerFormWindowToolInterface10formWindowEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerFormWindowToolInterface6editorEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerFormWindowToolInterface6actionEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerFormWindowToolInterface9activatedEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerFormWindowToolInterface11deactivatedEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerFormWindowToolInterface9saveToDomEP5DomUIP7QWidget")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerFormWindowToolInterface11loadFromDomEP5DomUIP7QWidget")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerFormWindowToolInterface11handleEventEP7QWidgetS1_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QDesignerFormEditorInterface
  //      *QDesignerFormWindowToolInterface::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  QDesignerFormWindowInterface
  //      *QDesignerFormWindowToolInterface::formWindow() const
  QDesignerFormWindowInterface *formWindow() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormWindowInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  QWidget *QDesignerFormWindowToolInterface::editor() const
  QWidget *editor() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return nullptr;
  }

  //  QAction *QDesignerFormWindowToolInterface::action() const
  QAction *action() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAction *>(cuteGiven);
    }
    return nullptr;
  }

  //  void QDesignerFormWindowToolInterface::activated()
  void activated() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowToolInterface::deactivated()
  void deactivated() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowToolInterface::saveToDom(DomUI *a0, QWidget
  //      *a1)
  void saveToDom(DomUI *a0, QWidget *a1) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall6>(taken[6]);
      cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerFormWindowToolInterface::saveToDom(a0, a1);
  }

  //  void QDesignerFormWindowToolInterface::loadFromDom(DomUI *a0, QWidget
  //      *a1)
  void loadFromDom(DomUI *a0, QWidget *a1) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall7>(taken[7]);
      cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerFormWindowToolInterface::loadFromDom(a0, a1);
  }

  //  bool QDesignerFormWindowToolInterface::handleEvent(QWidget *widget,
  //      QWidget *managedWidget, QEvent *event)
  bool handleEvent(
      QWidget *widget,
      QWidget *managedWidget,
      QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, widget, managedWidget, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall9 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall10 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall11 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall12 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall13 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall14 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall14>(taken[14]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowToolInterfaceCall15 cuteCall = reinterpret_cast<CuteQDesignerFormWindowToolInterfaceCall15>(taken[15]);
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
    return cuteClassMeta ? cuteClassMeta : QDesignerFormWindowToolInterface::metaObject();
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
    return QDesignerFormWindowToolInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerFormWindowToolInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK32QDesignerFormWindowToolInterface10metaObjectEv(
    const QDesignerFormWindowToolInterface *self) {
  return self->metaObject();
}

//  void *QDesignerFormWindowToolInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN32QDesignerFormWindowToolInterface11qt_metacastEPKc(
    QDesignerFormWindowToolInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerFormWindowToolInterface::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN32QDesignerFormWindowToolInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerFormWindowToolInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerFormWindowToolInterface::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN32QDesignerFormWindowToolInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerFormWindowToolInterface::tr(s, c, n));
}

//  QDesignerFormWindowToolInterface::QDesignerFormWindowToolInterface(QObjec
//      t *parent)
extern "C" Q_DECL_EXPORT
QDesignerFormWindowToolInterface *ritual_ZN32QDesignerFormWindowToolInterfaceC1EP7QObject(
    QObject *parent) {
  return new CuteQDesignerFormWindowToolInterface(parent);
}

//  QDesignerFormWindowToolInterface::~QDesignerFormWindowToolInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerFormWindowToolInterfaceD1Ev(
    QDesignerFormWindowToolInterface *self) {
  delete self;
}

//  QDesignerFormEditorInterface *QDesignerFormWindowToolInterface::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK32QDesignerFormWindowToolInterface4coreEv(
    const QDesignerFormWindowToolInterface *self) {
  return self->core();
}

//  QDesignerFormWindowInterface
//      *QDesignerFormWindowToolInterface::formWindow() const
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZNK32QDesignerFormWindowToolInterface10formWindowEv(
    const QDesignerFormWindowToolInterface *self) {
  return self->formWindow();
}

//  QWidget *QDesignerFormWindowToolInterface::editor() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK32QDesignerFormWindowToolInterface6editorEv(
    const QDesignerFormWindowToolInterface *self) {
  return self->editor();
}

//  QAction *QDesignerFormWindowToolInterface::action() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK32QDesignerFormWindowToolInterface6actionEv(
    const QDesignerFormWindowToolInterface *self) {
  return self->action();
}

//  void QDesignerFormWindowToolInterface::activated()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerFormWindowToolInterface9activatedEv(
    QDesignerFormWindowToolInterface *self) {
  self->activated();
}

//  void QDesignerFormWindowToolInterface::deactivated()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerFormWindowToolInterface11deactivatedEv(
    QDesignerFormWindowToolInterface *self) {
  self->deactivated();
}

//  bool QDesignerFormWindowToolInterface::handleEvent(QWidget *widget,
//      QWidget *managedWidget, QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN32QDesignerFormWindowToolInterface11handleEventEP7QWidgetS1_P6QEvent(
    QDesignerFormWindowToolInterface *self,
    QWidget *widget,
    QWidget *managedWidget,
    QEvent *event) {
  return self->handleEvent(widget, managedWidget, event);
}

//  a Python function taken by a CuteQDesignerFormWindowToolInterface, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerFormWindowToolInterface(
    QDesignerFormWindowToolInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerFormWindowToolInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerFormWindowToolInterface, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerFormWindowToolInterface() {
  return &QDesignerFormWindowToolInterface::staticMetaObject;
}

//  void QDesignerFormWindowToolInterface::saveToDom(DomUI *a0, QWidget *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QDesignerFormWindowToolInterface9saveToDomEP5DomUIP7QWidget(
    QDesignerFormWindowToolInterface *self,
    DomUI *a0,
    QWidget *a1) {
  self->QDesignerFormWindowToolInterface::saveToDom(a0, a1);
}

//  void QDesignerFormWindowToolInterface::loadFromDom(DomUI *a0, QWidget
//      *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QDesignerFormWindowToolInterface11loadFromDomEP5DomUIP7QWidget(
    QDesignerFormWindowToolInterface *self,
    DomUI *a0,
    QWidget *a1) {
  self->QDesignerFormWindowToolInterface::loadFromDom(a0, a1);
}

//  Written by hand on 2026-12-21, from here to the end: the functions
//  taking or giving a Dom class of 'ui4_p.h', each as Qt's object
//  itself has it, for an object Qt made.

//  void QDesignerFormWindowToolInterface::saveToDom(DomUI *a0, QWidget
//      *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerFormWindowToolInterface9saveToDomEP5DomUIP7QWidget(
    QDesignerFormWindowToolInterface *self,
    DomUI *a0,
    QWidget *a1) {
  self->saveToDom(a0, a1);
}

//  void QDesignerFormWindowToolInterface::loadFromDom(DomUI *a0, QWidget
//      *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerFormWindowToolInterface11loadFromDomEP5DomUIP7QWidget(
    QDesignerFormWindowToolInterface *self,
    DomUI *a0,
    QWidget *a1) {
  self->loadFromDom(a0, a1);
}
