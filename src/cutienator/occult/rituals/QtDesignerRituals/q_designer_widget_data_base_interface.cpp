//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractwidgetdatabase.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtDesigner/abstractwidgetdatabase.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QDesignerWidgetDataBaseInterface that Python can take functions over in. Every QDesignerWidgetDataBaseInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQDesignerWidgetDataBaseInterfaceCall0)(const void *, int *);
typedef void * (*CuteQDesignerWidgetDataBaseInterfaceCall1)(const void *, int, int *);
typedef int (*CuteQDesignerWidgetDataBaseInterfaceCall2)(const void *, QDesignerWidgetDataBaseItemInterface *, int *);
typedef void (*CuteQDesignerWidgetDataBaseInterfaceCall3)(const void *, int, QDesignerWidgetDataBaseItemInterface *, int *);
typedef void (*CuteQDesignerWidgetDataBaseInterfaceCall4)(const void *, QDesignerWidgetDataBaseItemInterface *, int *);
typedef int (*CuteQDesignerWidgetDataBaseInterfaceCall5)(const void *, QObject *, bool, int *);
typedef int (*CuteQDesignerWidgetDataBaseInterfaceCall6)(const void *, const QString *, bool, int *);
typedef void * (*CuteQDesignerWidgetDataBaseInterfaceCall7)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerWidgetDataBaseInterfaceCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerWidgetDataBaseInterfaceCall9)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerWidgetDataBaseInterfaceCall10)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerWidgetDataBaseInterfaceCall11)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerWidgetDataBaseInterfaceCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerWidgetDataBaseInterfaceCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerWidgetDataBaseInterfaceCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerWidgetDataBaseInterface : public QDesignerWidgetDataBaseInterface {
public:
  using QDesignerWidgetDataBaseInterface::QDesignerWidgetDataBaseInterface;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK32QDesignerWidgetDataBaseInterface5countEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerWidgetDataBaseInterface4itemEi")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerWidgetDataBaseInterface7indexOfEP36QDesignerWidgetDataBaseItemInterface")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerWidgetDataBaseInterface6insertEiP36QDesignerWidgetDataBaseItemInterface")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN32QDesignerWidgetDataBaseInterface6appendEP36QDesignerWidgetDataBaseItemInterface")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerWidgetDataBaseInterface13indexOfObjectEP7QObjectb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerWidgetDataBaseInterface16indexOfClassNameERK7QStringb")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QDesignerWidgetDataBaseInterface4coreEv")) {
      taken[7] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  int QDesignerWidgetDataBaseInterface::count() const
  int count() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerWidgetDataBaseInterface::count();
  }

  //  QDesignerWidgetDataBaseItemInterface
  //      *QDesignerWidgetDataBaseInterface::item(int index) const
  QDesignerWidgetDataBaseItemInterface *item(int index) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerWidgetDataBaseItemInterface *>(cuteGiven);
    }
    return QDesignerWidgetDataBaseInterface::item(index);
  }

  //  int QDesignerWidgetDataBaseInterface::indexOf(QDesignerWidgetDataBase
  //      ItemInterface *item) const
  int indexOf(QDesignerWidgetDataBaseItemInterface *item) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall2>(taken[2]);
      int cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerWidgetDataBaseInterface::indexOf(item);
  }

  //  void QDesignerWidgetDataBaseInterface::insert(int index,
  //      QDesignerWidgetDataBaseItemInterface *item)
  void insert(
      int index,
      QDesignerWidgetDataBaseItemInterface *item) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall3>(taken[3]);
      cuteCall(this, index, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerWidgetDataBaseInterface::insert(index, item);
  }

  //  void QDesignerWidgetDataBaseInterface::append(QDesignerWidgetDataBase
  //      ItemInterface *item)
  void append(QDesignerWidgetDataBaseItemInterface *item) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall4>(taken[4]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerWidgetDataBaseInterface::append(item);
  }

  //  int QDesignerWidgetDataBaseInterface::indexOfObject(QObject *object,
  //      bool resolveName) const
  int indexOfObject(QObject *object, bool resolveName) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall5>(taken[5]);
      int cuteGiven = cuteCall(this, object, resolveName, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerWidgetDataBaseInterface::indexOfObject(object, resolveName);
  }

  //  int QDesignerWidgetDataBaseInterface::indexOfClassName(const QString
  //      &className, bool resolveName) const
  int indexOfClassName(
      const QString &className,
      bool resolveName) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &className, resolveName, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerWidgetDataBaseInterface::indexOfClassName(className, resolveName);
  }

  //  QDesignerFormEditorInterface
  //      *QDesignerWidgetDataBaseInterface::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return QDesignerWidgetDataBaseInterface::core();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall9 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall10 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall11 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall12 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall13 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall13>(taken[13]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerWidgetDataBaseInterfaceCall14 cuteCall = reinterpret_cast<CuteQDesignerWidgetDataBaseInterfaceCall14>(taken[14]);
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
    return cuteClassMeta ? cuteClassMeta : QDesignerWidgetDataBaseInterface::metaObject();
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
    return QDesignerWidgetDataBaseInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerWidgetDataBaseInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK32QDesignerWidgetDataBaseInterface10metaObjectEv(
    const QDesignerWidgetDataBaseInterface *self) {
  return self->metaObject();
}

//  void *QDesignerWidgetDataBaseInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN32QDesignerWidgetDataBaseInterface11qt_metacastEPKc(
    QDesignerWidgetDataBaseInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerWidgetDataBaseInterface::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN32QDesignerWidgetDataBaseInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerWidgetDataBaseInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerWidgetDataBaseInterface::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN32QDesignerWidgetDataBaseInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerWidgetDataBaseInterface::tr(s, c, n));
}

//  QDesignerWidgetDataBaseInterface::QDesignerWidgetDataBaseInterface(QObjec
//      t *parent)
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseInterface *ritual_ZN32QDesignerWidgetDataBaseInterfaceC1EP7QObject(
    QObject *parent) {
  return new CuteQDesignerWidgetDataBaseInterface(parent);
}

//  QDesignerWidgetDataBaseInterface::~QDesignerWidgetDataBaseInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerWidgetDataBaseInterfaceD1Ev(
    QDesignerWidgetDataBaseInterface *self) {
  delete self;
}

//  int QDesignerWidgetDataBaseInterface::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QDesignerWidgetDataBaseInterface5countEv(
    const QDesignerWidgetDataBaseInterface *self) {
  return self->count();
}

//  QDesignerWidgetDataBaseItemInterface
//      *QDesignerWidgetDataBaseInterface::item(int index) const
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_ZNK32QDesignerWidgetDataBaseInterface4itemEi(
    const QDesignerWidgetDataBaseInterface *self,
    int index) {
  return self->item(index);
}

//  int QDesignerWidgetDataBaseInterface::indexOf(QDesignerWidgetDataBaseItem
//      Interface *item) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QDesignerWidgetDataBaseInterface7indexOfEP36QDesignerWidgetDataBaseItemInterface(
    const QDesignerWidgetDataBaseInterface *self,
    QDesignerWidgetDataBaseItemInterface *item) {
  return self->indexOf(item);
}

//  void QDesignerWidgetDataBaseInterface::insert(int index,
//      QDesignerWidgetDataBaseItemInterface *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerWidgetDataBaseInterface6insertEiP36QDesignerWidgetDataBaseItemInterface(
    QDesignerWidgetDataBaseInterface *self,
    int index,
    QDesignerWidgetDataBaseItemInterface *item) {
  self->insert(index, item);
}

//  void QDesignerWidgetDataBaseInterface::append(QDesignerWidgetDataBaseItem
//      Interface *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerWidgetDataBaseInterface6appendEP36QDesignerWidgetDataBaseItemInterface(
    QDesignerWidgetDataBaseInterface *self,
    QDesignerWidgetDataBaseItemInterface *item) {
  self->append(item);
}

//  int QDesignerWidgetDataBaseInterface::indexOfObject(QObject *object, bool
//      resolveName) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QDesignerWidgetDataBaseInterface13indexOfObjectEP7QObjectb(
    const QDesignerWidgetDataBaseInterface *self,
    QObject *object,
    bool resolveName) {
  return self->indexOfObject(object, resolveName);
}

//  int QDesignerWidgetDataBaseInterface::indexOfClassName(const QString
//      &className, bool resolveName) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QDesignerWidgetDataBaseInterface16indexOfClassNameERK7QStringb(
    const QDesignerWidgetDataBaseInterface *self,
    const QString *className,
    bool resolveName) {
  return self->indexOfClassName(*className, resolveName);
}

//  QDesignerFormEditorInterface *QDesignerWidgetDataBaseInterface::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK32QDesignerWidgetDataBaseInterface4coreEv(
    const QDesignerWidgetDataBaseInterface *self) {
  return self->core();
}

//  bool QDesignerWidgetDataBaseInterface::isContainer(QObject *object, bool
//      resolveName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QDesignerWidgetDataBaseInterface11isContainerEP7QObjectb(
    const QDesignerWidgetDataBaseInterface *self,
    QObject *object,
    bool resolveName) {
  return self->isContainer(object, resolveName);
}

//  bool QDesignerWidgetDataBaseInterface::isCustom(QObject *object, bool
//      resolveName) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK32QDesignerWidgetDataBaseInterface8isCustomEP7QObjectb(
    const QDesignerWidgetDataBaseInterface *self,
    QObject *object,
    bool resolveName) {
  return self->isCustom(object, resolveName);
}

//  void QDesignerWidgetDataBaseInterface::changed()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QDesignerWidgetDataBaseInterface7changedEv(
    QDesignerWidgetDataBaseInterface *self) {
  self->changed();
}

//  reads the data member QList<QDesignerWidgetDataBaseItemInterface *>
//      QDesignerWidgetDataBaseInterface::m_items
extern "C" Q_DECL_EXPORT
QList<QDesignerWidgetDataBaseItemInterface *> *ritual_get_32QDesignerWidgetDataBaseInterface7m_items(
    QDesignerWidgetDataBaseInterface *self) {
  return &self->m_items;
}

//  writes the data member QList<QDesignerWidgetDataBaseItemInterface *>
//      QDesignerWidgetDataBaseInterface::m_items
extern "C" Q_DECL_EXPORT
void ritual_set_32QDesignerWidgetDataBaseInterface7m_items(
    QDesignerWidgetDataBaseInterface *self,
    const QList<QDesignerWidgetDataBaseItemInterface *> *value) {
  self->m_items = *value;
}

//  a Python function taken by a CuteQDesignerWidgetDataBaseInterface, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerWidgetDataBaseInterface(
    QDesignerWidgetDataBaseInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerWidgetDataBaseInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerWidgetDataBaseInterface, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerWidgetDataBaseInterface() {
  return &QDesignerWidgetDataBaseInterface::staticMetaObject;
}

//  int QDesignerWidgetDataBaseInterface::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK32QDesignerWidgetDataBaseInterface5countEv(
    const QDesignerWidgetDataBaseInterface *self) {
  return self->QDesignerWidgetDataBaseInterface::count();
}

//  QDesignerWidgetDataBaseItemInterface
//      *QDesignerWidgetDataBaseInterface::item(int index) const
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_own_ZNK32QDesignerWidgetDataBaseInterface4itemEi(
    const QDesignerWidgetDataBaseInterface *self,
    int index) {
  return self->QDesignerWidgetDataBaseInterface::item(index);
}

//  int QDesignerWidgetDataBaseInterface::indexOf(QDesignerWidgetDataBaseItem
//      Interface *item) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK32QDesignerWidgetDataBaseInterface7indexOfEP36QDesignerWidgetDataBaseItemInterface(
    const QDesignerWidgetDataBaseInterface *self,
    QDesignerWidgetDataBaseItemInterface *item) {
  return self->QDesignerWidgetDataBaseInterface::indexOf(item);
}

//  void QDesignerWidgetDataBaseInterface::insert(int index,
//      QDesignerWidgetDataBaseItemInterface *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QDesignerWidgetDataBaseInterface6insertEiP36QDesignerWidgetDataBaseItemInterface(
    QDesignerWidgetDataBaseInterface *self,
    int index,
    QDesignerWidgetDataBaseItemInterface *item) {
  self->QDesignerWidgetDataBaseInterface::insert(index, item);
}

//  void QDesignerWidgetDataBaseInterface::append(QDesignerWidgetDataBaseItem
//      Interface *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN32QDesignerWidgetDataBaseInterface6appendEP36QDesignerWidgetDataBaseItemInterface(
    QDesignerWidgetDataBaseInterface *self,
    QDesignerWidgetDataBaseItemInterface *item) {
  self->QDesignerWidgetDataBaseInterface::append(item);
}

//  int QDesignerWidgetDataBaseInterface::indexOfObject(QObject *object, bool
//      resolveName) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK32QDesignerWidgetDataBaseInterface13indexOfObjectEP7QObjectb(
    const QDesignerWidgetDataBaseInterface *self,
    QObject *object,
    bool resolveName) {
  return self->QDesignerWidgetDataBaseInterface::indexOfObject(
      object,
      resolveName);
}

//  int QDesignerWidgetDataBaseInterface::indexOfClassName(const QString
//      &className, bool resolveName) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK32QDesignerWidgetDataBaseInterface16indexOfClassNameERK7QStringb(
    const QDesignerWidgetDataBaseInterface *self,
    const QString *className,
    bool resolveName) {
  return self->QDesignerWidgetDataBaseInterface::indexOfClassName(
      *className,
      resolveName);
}

//  QDesignerFormEditorInterface *QDesignerWidgetDataBaseInterface::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_own_ZNK32QDesignerWidgetDataBaseInterface4coreEv(
    const QDesignerWidgetDataBaseInterface *self) {
  return self->QDesignerWidgetDataBaseInterface::core();
}
