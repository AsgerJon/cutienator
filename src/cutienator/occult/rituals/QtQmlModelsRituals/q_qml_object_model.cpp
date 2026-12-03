//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlobjectmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlobjectmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  A QQmlObjectModel that Python can take functions over in. Every QQmlObjectModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_object_model)
typedef int (*CuteQQmlObjectModelCall0)(const void *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef bool (*CuteQQmlObjectModelCall1)(const void *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef void * (*CuteQQmlObjectModelCall2)(const void *, int, int, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef int (*CuteQQmlObjectModelCall3)(const void *, QObject *, int, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef const QVariant * (*CuteQQmlObjectModelCall4)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef void (*CuteQQmlObjectModelCall5)(const void *, const QList<QByteArray> *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef int (*CuteQQmlObjectModelCall6)(const void *, int, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef int (*CuteQQmlObjectModelCall7)(const void *, QObject *, QObject *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef void (*CuteQQmlObjectModelCall8)(const void *, int, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef void (*CuteQQmlObjectModelCall9)(const void *, int, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef int (*CuteQQmlObjectModelCall10)(const void *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef void * (*CuteQQmlObjectModelCall11)(const void *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
typedef bool (*CuteQQmlObjectModelCall12)(const void *, int, const QString *, const QVariant *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlObjectModelCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlObjectModelCall14)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlObjectModelCall15)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlObjectModelCall16)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlObjectModelCall17)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlObjectModelCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlObjectModelCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlObjectModel : public QQmlObjectModel {
public:
  using QQmlObjectModel::QQmlObjectModel;
  void *taken[20] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel5countEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel7isValidEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel6objectEiN13QQmlIncubator14IncubationModeE")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel7releaseEP7QObjectNS_12ReusableFlagE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel12variantValueEiRK7QString")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel15setWatchedRolesERK5QListI10QByteArrayE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel16incubationStatusEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel7indexOfEP7QObjectS1_")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel6cancelEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel22drainReusableItemsPoolEi")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel8poolSizeEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel17abstractItemModelEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel19setRequiredPropertyEiRK7QStringRK8QVariant")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(qml_object_model)
  //  int QQmlObjectModel::count() const
  int count() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall0 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlObjectModel::count();
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  bool QQmlObjectModel::isValid() const
  bool isValid() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall1 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlObjectModel::isValid();
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  QObject *QQmlObjectModel::object(int index,
  //      QQmlIncubator::IncubationMode incubationMode)
  QObject *object(
      int index,
      QQmlIncubator::IncubationMode incubationMode) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall2 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, index, static_cast<int>(incubationMode), &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QQmlObjectModel::object(index, incubationMode);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  ReleaseFlags QQmlObjectModel::release(QObject *object, ReusableFlag
  //      reusable)
  QQmlInstanceModel::ReleaseFlags release(
      QObject *object,
      QQmlInstanceModel::ReusableFlag reusable) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall3 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall3>(taken[3]);
      int cuteGiven = cuteCall(this, object, static_cast<int>(reusable), &cuteHandled);
      if (cuteHandled) return QFlags<QQmlInstanceModel::ReleaseFlag>::fromInt(cuteGiven);
    }
    return QQmlObjectModel::release(object, reusable);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  QVariant QQmlObjectModel::variantValue(int index, const QString
  //      &role)
  QVariant variantValue(int index, const QString &role) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall4 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall4>(taken[4]);
      const QVariant * cuteGiven = cuteCall(this, index, &role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlObjectModel::variantValue(index, role);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  void QQmlObjectModel::setWatchedRoles(const QList<QByteArray> &a0)
  void setWatchedRoles(const QList<QByteArray> &a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall5 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall5>(taken[5]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlObjectModel::setWatchedRoles(a0);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  QQmlIncubator::Status QQmlObjectModel::incubationStatus(int index)
  QQmlIncubator::Status incubationStatus(int index) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall6 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall6>(taken[6]);
      int cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QQmlIncubator::Status>(cuteGiven);
    }
    return QQmlObjectModel::incubationStatus(index);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  int QQmlObjectModel::indexOf(QObject *object, QObject *objectContext)
  //      const
  int indexOf(QObject *object, QObject *objectContext) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall7 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall7>(taken[7]);
      int cuteGiven = cuteCall(this, object, objectContext, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlObjectModel::indexOf(object, objectContext);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  void QQmlInstanceModel::cancel(int a0)
  void cancel(int a0) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall8 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall8>(taken[8]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlInstanceModel::cancel(a0);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  void QQmlInstanceModel::drainReusableItemsPool(int maxPoolTime)
  void drainReusableItemsPool(int maxPoolTime) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall9 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall9>(taken[9]);
      cuteCall(this, maxPoolTime, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlInstanceModel::drainReusableItemsPool(maxPoolTime);
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  int QQmlInstanceModel::poolSize()
  int poolSize() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall10 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall10>(taken[10]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlInstanceModel::poolSize();
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  const QAbstractItemModel *QQmlInstanceModel::abstractItemModel()
  //      const
  const QAbstractItemModel *abstractItemModel() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall11 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QAbstractItemModel *>(cuteGiven);
    }
    return QQmlInstanceModel::abstractItemModel();
  }
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
  //  bool QQmlInstanceModel::setRequiredProperty(int index, const QString
  //      &name, const QVariant &value)
  bool setRequiredProperty(
      int index,
      const QString &name,
      const QVariant &value) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall12 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, index, &name, &value, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlInstanceModel::setRequiredProperty(index, name, value);
  }
#endif  // QT_CONFIG(qml_object_model)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall13 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall14 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall15 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall16 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall17 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall18 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall18>(taken[18]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQmlObjectModelCall19 cuteCall = reinterpret_cast<CuteQQmlObjectModelCall19>(taken[19]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlObjectModel::metaObject();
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
    return QQmlObjectModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlObjectModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QQmlObjectModel10metaObjectEv(
    const QQmlObjectModel *self) {
  return self->metaObject();
}

//  void *QQmlObjectModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QQmlObjectModel11qt_metacastEPKc(
    QQmlObjectModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlObjectModel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QQmlObjectModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlObjectModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlObjectModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQmlObjectModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlObjectModel::tr(s, c, n));
}

//  QQmlObjectModelPrivate *QQmlObjectModel::d_func()
extern "C" Q_DECL_EXPORT
QQmlObjectModelPrivate *ritual_ZN15QQmlObjectModel6d_funcEv(
    QQmlObjectModel *self) {
  return self->d_func();
}

//  const QQmlObjectModelPrivate *QQmlObjectModel::d_func() const
extern "C" Q_DECL_EXPORT
const QQmlObjectModelPrivate *ritual_ZNK15QQmlObjectModel6d_funcEv(
    const QQmlObjectModel *self) {
  return self->d_func();
}

//  void QQmlObjectModel::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel21qt_qmlMarker_attachedEv(
    QQmlObjectModel *self) {
  self->qt_qmlMarker_attached();
}

//  QQmlObjectModel::QQmlObjectModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlObjectModel *ritual_ZN15QQmlObjectModelC1EP7QObject(QObject *parent) {
  return new CuteQQmlObjectModel(parent);
}

//  QQmlObjectModel::~QQmlObjectModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModelD1Ev(QQmlObjectModel *self) {
  delete self;
}

//  int QQmlObjectModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlObjectModel5countEv(const QQmlObjectModel *self) {
  return self->count();
}

//  bool QQmlObjectModel::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QQmlObjectModel7isValidEv(const QQmlObjectModel *self) {
  return self->isValid();
}

//  QObject *QQmlObjectModel::object(int index, QQmlIncubator::IncubationMode
//      incubationMode)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN15QQmlObjectModel6objectEiN13QQmlIncubator14IncubationModeE(
    QQmlObjectModel *self,
    int index,
    QQmlIncubator::IncubationMode incubationMode) {
  return self->object(index, incubationMode);
}

//  ReleaseFlags QQmlObjectModel::release(QObject *object, ReusableFlag
//      reusable)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QQmlObjectModel7releaseEP7QObjectN17QQmlInstanceModel12ReusableFlagE(
    QQmlObjectModel *self,
    QObject *object,
    QQmlInstanceModel::ReusableFlag reusable) {
  return static_cast<int>(self->release(object, reusable).toInt());
}

//  QVariant QQmlObjectModel::variantValue(int index, const QString &role)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN15QQmlObjectModel12variantValueEiRK7QString(
    QQmlObjectModel *self,
    int index,
    const QString *role) {
  return new QVariant(self->variantValue(index, *role));
}

//  void QQmlObjectModel::setWatchedRoles(const QList<QByteArray> &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel15setWatchedRolesERK5QListI10QByteArrayE(
    QQmlObjectModel *self,
    const QList<QByteArray> *a0) {
  self->setWatchedRoles(*a0);
}

//  QQmlIncubator::Status QQmlObjectModel::incubationStatus(int index)
extern "C" Q_DECL_EXPORT
QQmlIncubator::Status ritual_ZN15QQmlObjectModel16incubationStatusEi(
    QQmlObjectModel *self,
    int index) {
  return self->incubationStatus(index);
}

//  int QQmlObjectModel::indexOf(QObject *object, QObject *objectContext)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQmlObjectModel7indexOfEP7QObjectS1_(
    const QQmlObjectModel *self,
    QObject *object,
    QObject *objectContext) {
  return self->indexOf(object, objectContext);
}

//  QQmlListProperty<QObject> QQmlObjectModel::children()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN15QQmlObjectModel8childrenEv(
    QQmlObjectModel *self) {
  return new QQmlListProperty<QObject>(self->children());
}

//  QQmlObjectModelAttached *QQmlObjectModel::qmlAttachedProperties(QObject
//      *obj)
extern "C" Q_DECL_EXPORT
QQmlObjectModelAttached *ritual_ZN15QQmlObjectModel21qmlAttachedPropertiesEP7QObject(
    QObject *obj) {
  return QQmlObjectModel::qmlAttachedProperties(obj);
}

//  QObject *QQmlObjectModel::get(int index) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK15QQmlObjectModel3getEi(
    const QQmlObjectModel *self,
    int index) {
  return self->get(index);
}

//  void QQmlObjectModel::append(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel6appendEP7QObject(
    QQmlObjectModel *self,
    QObject *object) {
  self->append(object);
}

//  void QQmlObjectModel::insert(int index, QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel6insertEiP7QObject(
    QQmlObjectModel *self,
    int index,
    QObject *object) {
  self->insert(index, object);
}

//  void QQmlObjectModel::move(int from, int to, int n)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel4moveEiii(
    QQmlObjectModel *self,
    int from,
    int to,
    int n) {
  self->move(from, to, n);
}

//  void QQmlObjectModel::remove(int index, int n)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel6removeEii(
    QQmlObjectModel *self,
    int index,
    int n) {
  self->remove(index, n);
}

//  void QQmlObjectModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel5clearEv(QQmlObjectModel *self) {
  self->clear();
}

//  void QQmlObjectModel::childrenChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQmlObjectModel15childrenChangedEv(QQmlObjectModel *self) {
  self->childrenChanged();
}

//  a Python function taken by a CuteQQmlObjectModel, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlObjectModel(
    QQmlObjectModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlObjectModel *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlObjectModel, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlObjectModel() {
  return &QQmlObjectModel::staticMetaObject;
}

//  int QQmlObjectModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK15QQmlObjectModel5countEv(const QQmlObjectModel *self) {
  return self->QQmlObjectModel::count();
}

//  bool QQmlObjectModel::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QQmlObjectModel7isValidEv(const QQmlObjectModel *self) {
  return self->QQmlObjectModel::isValid();
}

//  QObject *QQmlObjectModel::object(int index, QQmlIncubator::IncubationMode
//      incubationMode)
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZN15QQmlObjectModel6objectEiN13QQmlIncubator14IncubationModeE(
    QQmlObjectModel *self,
    int index,
    QQmlIncubator::IncubationMode incubationMode) {
  return self->QQmlObjectModel::object(index, incubationMode);
}

//  ReleaseFlags QQmlObjectModel::release(QObject *object, ReusableFlag
//      reusable)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN15QQmlObjectModel7releaseEP7QObjectN17QQmlInstanceModel12ReusableFlagE(
    QQmlObjectModel *self,
    QObject *object,
    QQmlInstanceModel::ReusableFlag reusable) {
  return static_cast<int>(
      self->QQmlObjectModel::release(
          object,
          reusable).toInt());
}

//  QVariant QQmlObjectModel::variantValue(int index, const QString &role)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN15QQmlObjectModel12variantValueEiRK7QString(
    QQmlObjectModel *self,
    int index,
    const QString *role) {
  return new QVariant(self->QQmlObjectModel::variantValue(index, *role));
}

//  QQmlIncubator::Status QQmlObjectModel::incubationStatus(int index)
extern "C" Q_DECL_EXPORT
QQmlIncubator::Status ritual_own_ZN15QQmlObjectModel16incubationStatusEi(
    QQmlObjectModel *self,
    int index) {
  return self->QQmlObjectModel::incubationStatus(index);
}

//  int QQmlObjectModel::indexOf(QObject *object, QObject *objectContext)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK15QQmlObjectModel7indexOfEP7QObjectS1_(
    const QQmlObjectModel *self,
    QObject *object,
    QObject *objectContext) {
  return self->QQmlObjectModel::indexOf(object, objectContext);
}

//  a QQmlListProperty<QObject> a ritual of QQmlObjectModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlObjectModel__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_object_model)
#endif  // QT_CONFIG(qml_object_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)

//  void QQmlObjectModel::setWatchedRoles(const QList<QByteArray> &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QQmlObjectModel15setWatchedRolesERK5QListI10QByteArrayE(
    QQmlObjectModel *self,
    const QList<QByteArray> *a0) {
  self->QQmlObjectModel::setWatchedRoles(*a0);
}

#endif  // QT_CONFIG(qml_object_model)
#endif  // QT_CONFIG(qml_object_model)
