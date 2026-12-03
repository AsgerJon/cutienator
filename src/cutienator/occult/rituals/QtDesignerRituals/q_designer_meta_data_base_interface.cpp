//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractmetadatabase.h, Qt 6.12.0. Changes made here are lost.
#include <QtDesigner/abstractmetadatabase.h>
#include <QtCore/qstring.h>
#include <QtCore/qobject.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QDesignerMetaDataBaseInterface that Python can take functions over in. Every QDesignerMetaDataBaseInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQDesignerMetaDataBaseInterfaceCall0)(const void *, QObject *, int *);
typedef void (*CuteQDesignerMetaDataBaseInterfaceCall1)(const void *, QObject *, int *);
typedef void (*CuteQDesignerMetaDataBaseInterfaceCall2)(const void *, QObject *, int *);
typedef const QList<QObject *> * (*CuteQDesignerMetaDataBaseInterfaceCall3)(const void *, int *);
typedef void * (*CuteQDesignerMetaDataBaseInterfaceCall4)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerMetaDataBaseInterfaceCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerMetaDataBaseInterfaceCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMetaDataBaseInterfaceCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMetaDataBaseInterfaceCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMetaDataBaseInterfaceCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMetaDataBaseInterfaceCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMetaDataBaseInterfaceCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerMetaDataBaseInterface : public QDesignerMetaDataBaseInterface {
public:
  using QDesignerMetaDataBaseInterface::QDesignerMetaDataBaseInterface;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK30QDesignerMetaDataBaseInterface4itemEP7QObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN30QDesignerMetaDataBaseInterface3addEP7QObject")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN30QDesignerMetaDataBaseInterface6removeEP7QObject")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK30QDesignerMetaDataBaseInterface7objectsEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK30QDesignerMetaDataBaseInterface4coreEv")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QDesignerMetaDataBaseItemInterface
  //      *QDesignerMetaDataBaseInterface::item(QObject *object) const
  QDesignerMetaDataBaseItemInterface *item(QObject *object) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerMetaDataBaseItemInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  void QDesignerMetaDataBaseInterface::add(QObject *object)
  void add(QObject *object) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall1>(taken[1]);
      cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerMetaDataBaseInterface::remove(QObject *object)
  void remove(QObject *object) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall2>(taken[2]);
      cuteCall(this, object, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QList<QObject *> QDesignerMetaDataBaseInterface::objects() const
  QList<QObject *> objects() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall3>(taken[3]);
      const QList<QObject *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }

  //  QDesignerFormEditorInterface *QDesignerMetaDataBaseInterface::core()
  //      const
  QDesignerFormEditorInterface *core() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall9 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall10 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall10>(taken[10]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerMetaDataBaseInterfaceCall11 cuteCall = reinterpret_cast<CuteQDesignerMetaDataBaseInterfaceCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QDesignerMetaDataBaseInterface::metaObject();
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
    return QDesignerMetaDataBaseInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerMetaDataBaseInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK30QDesignerMetaDataBaseInterface10metaObjectEv(
    const QDesignerMetaDataBaseInterface *self) {
  return self->metaObject();
}

//  void *QDesignerMetaDataBaseInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN30QDesignerMetaDataBaseInterface11qt_metacastEPKc(
    QDesignerMetaDataBaseInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerMetaDataBaseInterface::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN30QDesignerMetaDataBaseInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerMetaDataBaseInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerMetaDataBaseInterface::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN30QDesignerMetaDataBaseInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerMetaDataBaseInterface::tr(s, c, n));
}

//  QDesignerMetaDataBaseInterface::~QDesignerMetaDataBaseInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QDesignerMetaDataBaseInterfaceD1Ev(
    QDesignerMetaDataBaseInterface *self) {
  delete self;
}

//  QDesignerMetaDataBaseItemInterface
//      *QDesignerMetaDataBaseInterface::item(QObject *object) const
extern "C" Q_DECL_EXPORT
QDesignerMetaDataBaseItemInterface *ritual_ZNK30QDesignerMetaDataBaseInterface4itemEP7QObject(
    const QDesignerMetaDataBaseInterface *self,
    QObject *object) {
  return self->item(object);
}

//  void QDesignerMetaDataBaseInterface::add(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QDesignerMetaDataBaseInterface3addEP7QObject(
    QDesignerMetaDataBaseInterface *self,
    QObject *object) {
  self->add(object);
}

//  void QDesignerMetaDataBaseInterface::remove(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QDesignerMetaDataBaseInterface6removeEP7QObject(
    QDesignerMetaDataBaseInterface *self,
    QObject *object) {
  self->remove(object);
}

//  QList<QObject *> QDesignerMetaDataBaseInterface::objects() const
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_ZNK30QDesignerMetaDataBaseInterface7objectsEv(
    const QDesignerMetaDataBaseInterface *self) {
  return new QList<QObject *>(self->objects());
}

//  QDesignerFormEditorInterface *QDesignerMetaDataBaseInterface::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK30QDesignerMetaDataBaseInterface4coreEv(
    const QDesignerMetaDataBaseInterface *self) {
  return self->core();
}

//  void QDesignerMetaDataBaseInterface::changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QDesignerMetaDataBaseInterface7changedEv(
    QDesignerMetaDataBaseInterface *self) {
  self->changed();
}

//  a Python function taken by a CuteQDesignerMetaDataBaseInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerMetaDataBaseInterface(
    QDesignerMetaDataBaseInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerMetaDataBaseInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerMetaDataBaseInterface, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerMetaDataBaseInterface() {
  return &QDesignerMetaDataBaseInterface::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDesignerMetaDataBaseInterface::QDesignerMetaDataBaseInterface(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QDesignerMetaDataBaseInterface *ritual_ZN30QDesignerMetaDataBaseInterfaceC1EP7QObject(
    QObject *parent) {
  return new CuteQDesignerMetaDataBaseInterface(parent);
}
