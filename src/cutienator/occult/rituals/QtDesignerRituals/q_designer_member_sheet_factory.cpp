//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_membersheet_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_membersheet_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QDesignerMemberSheetFactory may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDesignerMemberSheetFactory : QDesignerMemberSheetFactory {
  using QDesignerMemberSheetFactory::createExtension;
};

//  A QDesignerMemberSheetFactory that Python can take functions over in. Every QDesignerMemberSheetFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQDesignerMemberSheetFactoryCall0)(const void *, QObject *, const QString *, QObject *, int *);
typedef void * (*CuteQDesignerMemberSheetFactoryCall1)(const void *, QObject *, const QString *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerMemberSheetFactoryCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerMemberSheetFactoryCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetFactoryCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetFactoryCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetFactoryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetFactoryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetFactoryCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerMemberSheetFactory : public QDesignerMemberSheetFactory {
public:
  using QDesignerMemberSheetFactory::QDesignerMemberSheetFactory;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK17QExtensionFactory15createExtensionEP7QObjectRK7QStringS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QAbstractExtensionFactory9extensionEP7QObjectRK7QString")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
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

  //  QObject *QDesignerMemberSheetFactory::createExtension(QObject
  //      *object, const QString &iid, QObject *parent) const
  QObject *createExtension(
      QObject *object,
      const QString &iid,
      QObject *parent) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQDesignerMemberSheetFactoryCall0 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall0>(taken[0]);
      void * given = call(this, object, &iid, parent, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QDesignerMemberSheetFactory::createExtension(object, iid, parent);
  }

  //  QObject *QExtensionFactory::extension(QObject *object, const QString
  //      &iid) const
  QObject *extension(QObject *object, const QString &iid) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQDesignerMemberSheetFactoryCall1 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall1>(taken[1]);
      void * given = call(this, object, &iid, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QExtensionFactory::extension(object, iid);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDesignerMemberSheetFactoryCall2 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQDesignerMemberSheetFactoryCall3 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDesignerMemberSheetFactoryCall4 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall4>(taken[4]);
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
      CuteQDesignerMemberSheetFactoryCall5 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall5>(taken[5]);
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
      CuteQDesignerMemberSheetFactoryCall6 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall6>(taken[6]);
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
      CuteQDesignerMemberSheetFactoryCall7 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall7>(taken[7]);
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
      CuteQDesignerMemberSheetFactoryCall8 call = reinterpret_cast<CuteQDesignerMemberSheetFactoryCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QDesignerMemberSheetFactory::metaObject();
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
    return QDesignerMemberSheetFactory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerMemberSheetFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QDesignerMemberSheetFactory10metaObjectEv(
    const QDesignerMemberSheetFactory *self) {
  return self->metaObject();
}

//  void *QDesignerMemberSheetFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QDesignerMemberSheetFactory11qt_metacastEPKc(
    QDesignerMemberSheetFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerMemberSheetFactory::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QDesignerMemberSheetFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerMemberSheetFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerMemberSheetFactory::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QDesignerMemberSheetFactory2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerMemberSheetFactory::tr(s, c, n));
}

//  QDesignerMemberSheetFactory::QDesignerMemberSheetFactory(QExtensionManage
//      r *parent)
extern "C" Q_DECL_EXPORT
QDesignerMemberSheetFactory *ritual_ZN27QDesignerMemberSheetFactoryC1EP17QExtensionManager(
    QExtensionManager *parent) {
  return new CuteQDesignerMemberSheetFactory(parent);
}

//  QObject *QDesignerMemberSheetFactory::createExtension(QObject *object,
//      const QString &iid, QObject *parent) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK27QDesignerMemberSheetFactory15createExtensionEP7QObjectRK7QStringS1_(
    const QDesignerMemberSheetFactory *self,
    QObject *object,
    const QString *iid,
    QObject *parent) {
  return self->createExtension(object, *iid, parent);
}

//  a Python function taken by a CuteQDesignerMemberSheetFactory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerMemberSheetFactory(
    QDesignerMemberSheetFactory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerMemberSheetFactory *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerMemberSheetFactory, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerMemberSheetFactory() {
  return &QDesignerMemberSheetFactory::staticMetaObject;
}

//  QObject *QDesignerMemberSheetFactory::createExtension(QObject *object,
//      const QString &iid, QObject *parent) const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK27QDesignerMemberSheetFactory15createExtensionEP7QObjectRK7QStringS1_(
    const QDesignerMemberSheetFactory *self,
    QObject *object,
    const QString *iid,
    QObject *parent) {
  return static_cast<const OwnQDesignerMemberSheetFactory *>(self)->OwnQDesignerMemberSheetFactory::createExtension(
      object,
      *iid,
      parent);
}
