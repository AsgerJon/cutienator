//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25, mended on 2026-11-26: added by hand,
//  instances of templates of the class: 7. Kept as it is when the generator
//  runs again.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtQuick/6.12.0/QtQuick/private/qquickrepeater_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qquickrepeater_p_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qquickitemview_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlinstantiator_p.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlinstantiator_p_p.h>

//  A QQmlDelegateModel that Python can take functions over in. Every QQmlDelegateModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlDelegateModelCall0)(const void *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlDelegateModelCall1)(const void *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef int (*CuteQQmlDelegateModelCall2)(const void *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef bool (*CuteQQmlDelegateModelCall3)(const void *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef void * (*CuteQQmlDelegateModelCall4)(const void *, int, int, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef int (*CuteQQmlDelegateModelCall5)(const void *, QObject *, int, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlDelegateModelCall6)(const void *, int, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef const QVariant * (*CuteQQmlDelegateModelCall7)(const void *, int, const QString *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlDelegateModelCall8)(const void *, const QList<QByteArray> *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef int (*CuteQQmlDelegateModelCall9)(const void *, int, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlDelegateModelCall10)(const void *, int, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef int (*CuteQQmlDelegateModelCall11)(const void *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef int (*CuteQQmlDelegateModelCall12)(const void *, QObject *, QObject *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
typedef void * (*CuteQQmlDelegateModelCall13)(const void *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(qml_delegate_model)
typedef bool (*CuteQQmlDelegateModelCall14)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(qml_object_model)
typedef bool (*CuteQQmlDelegateModelCall15)(const void *, int, const QString *, const QVariant *, int *);
#endif  // QT_CONFIG(qml_object_model)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlDelegateModelCall16)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDelegateModelCall17)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDelegateModelCall18)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDelegateModelCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDelegateModelCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDelegateModelCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlDelegateModel : public QQmlDelegateModel {
public:
  using QQmlDelegateModel::QQmlDelegateModel;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel5countEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel7isValidEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel6objectEiN13QQmlIncubator14IncubationModeE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel7releaseEP7QObjectNS_12ReusableFlagE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel6cancelEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel12variantValueEiRK7QString")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel15setWatchedRolesERK5QListI10QByteArrayE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel16incubationStatusEi")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel22drainReusableItemsPoolEi")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel8poolSizeEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel7indexOfEP7QObjectS1_")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZNK17QQmlInstanceModel17abstractItemModelEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(qml_object_model)
    if (!std::strcmp(key, "_ZN17QQmlInstanceModel19setRequiredPropertyEiRK7QStringRK8QVariant")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_object_model)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(qml_delegate_model)
  //  void QQmlDelegateModel::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall0 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlDelegateModel::classBegin();
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  void QQmlDelegateModel::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall1 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlDelegateModel::componentComplete();
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  int QQmlDelegateModel::count() const
  int count() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall2 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlDelegateModel::count();
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  bool QQmlDelegateModel::isValid() const
  bool isValid() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall3 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlDelegateModel::isValid();
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  QObject *QQmlDelegateModel::object(int index,
  //      QQmlIncubator::IncubationMode incubationMode)
  QObject *object(
      int index,
      QQmlIncubator::IncubationMode incubationMode) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall4 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, index, static_cast<int>(incubationMode), &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QQmlDelegateModel::object(index, incubationMode);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  ReleaseFlags QQmlDelegateModel::release(QObject *object, ReusableFlag
  //      reusableFlag)
  QQmlInstanceModel::ReleaseFlags release(
      QObject *object,
      QQmlInstanceModel::ReusableFlag reusableFlag) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall5 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall5>(taken[5]);
      int cuteGiven = cuteCall(this, object, static_cast<int>(reusableFlag), &cuteHandled);
      if (cuteHandled) return QFlags<QQmlInstanceModel::ReleaseFlag>::fromInt(cuteGiven);
    }
    return QQmlDelegateModel::release(object, reusableFlag);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  void QQmlDelegateModel::cancel(int index)
  void cancel(int index) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall6 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall6>(taken[6]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlDelegateModel::cancel(index);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  QVariant QQmlDelegateModel::variantValue(int index, const QString
  //      &role)
  QVariant variantValue(int index, const QString &role) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall7 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall7>(taken[7]);
      const QVariant * cuteGiven = cuteCall(this, index, &role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlDelegateModel::variantValue(index, role);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  void QQmlDelegateModel::setWatchedRoles(const QList<QByteArray>
  //      &roles)
  void setWatchedRoles(const QList<QByteArray> &roles) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall8 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall8>(taken[8]);
      cuteCall(this, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlDelegateModel::setWatchedRoles(roles);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  QQmlIncubator::Status QQmlDelegateModel::incubationStatus(int index)
  QQmlIncubator::Status incubationStatus(int index) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall9 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall9>(taken[9]);
      int cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QQmlIncubator::Status>(cuteGiven);
    }
    return QQmlDelegateModel::incubationStatus(index);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  void QQmlDelegateModel::drainReusableItemsPool(int maxPoolTime)
  void drainReusableItemsPool(int maxPoolTime) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall10 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall10>(taken[10]);
      cuteCall(this, maxPoolTime, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlDelegateModel::drainReusableItemsPool(maxPoolTime);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  int QQmlDelegateModel::poolSize()
  int poolSize() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall11 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall11>(taken[11]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlDelegateModel::poolSize();
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  int QQmlDelegateModel::indexOf(QObject *object, QObject
  //      *objectContext) const
  int indexOf(QObject *object, QObject *objectContext) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall12 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall12>(taken[12]);
      int cuteGiven = cuteCall(this, object, objectContext, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlDelegateModel::indexOf(object, objectContext);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if QT_CONFIG(qml_object_model)
#if QT_CONFIG(qml_delegate_model)
  //  const QAbstractItemModel *QQmlDelegateModel::abstractItemModel()
  //      const
  const QAbstractItemModel *abstractItemModel() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall13 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QAbstractItemModel *>(cuteGiven);
    }
    return QQmlDelegateModel::abstractItemModel();
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_object_model)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(qml_delegate_model)
  //  bool QQmlDelegateModel::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall14 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlDelegateModel::event(a0);
  }
#endif  // QT_CONFIG(qml_delegate_model)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(qml_object_model)
  //  bool QQmlInstanceModel::setRequiredProperty(int index, const QString
  //      &name, const QVariant &value)
  bool setRequiredProperty(
      int index,
      const QString &name,
      const QVariant &value) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall15 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, index, &name, &value, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlInstanceModel::setRequiredProperty(index, name, value);
  }
#endif  // QT_CONFIG(qml_object_model)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall16 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall17 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall18 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall19 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall20 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall20>(taken[20]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelCall21 cuteCall = reinterpret_cast<CuteQQmlDelegateModelCall21>(taken[21]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlDelegateModel::metaObject();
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
    return QQmlDelegateModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlDelegateModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQmlDelegateModel10metaObjectEv(
    const QQmlDelegateModel *self) {
  return self->metaObject();
}

//  void *QQmlDelegateModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQmlDelegateModel11qt_metacastEPKc(
    QQmlDelegateModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlDelegateModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQmlDelegateModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlDelegateModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlDelegateModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQmlDelegateModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlDelegateModel::tr(s, c, n));
}

//  QQmlDelegateModelPrivate *QQmlDelegateModel::d_func()
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPrivate *ritual_ZN17QQmlDelegateModel6d_funcEv(
    QQmlDelegateModel *self) {
  return self->d_func();
}

//  const QQmlDelegateModelPrivate *QQmlDelegateModel::d_func() const
extern "C" Q_DECL_EXPORT
const QQmlDelegateModelPrivate *ritual_ZNK17QQmlDelegateModel6d_funcEv(
    const QQmlDelegateModel *self) {
  return self->d_func();
}

//  void QQmlDelegateModel::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel21qt_qmlMarker_attachedEv(
    QQmlDelegateModel *self) {
  self->qt_qmlMarker_attached();
}

//  QQmlDelegateModel::QQmlDelegateModel()
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZN17QQmlDelegateModelC1Ev() {
  return new CuteQQmlDelegateModel();
}

//  QQmlDelegateModel::QQmlDelegateModel(QQmlContext *a0, QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZN17QQmlDelegateModelC1EP11QQmlContextP7QObject(
    QQmlContext *a0,
    QObject *parent) {
  return new CuteQQmlDelegateModel(a0, parent);
}

//  QQmlDelegateModel::~QQmlDelegateModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModelD1Ev(QQmlDelegateModel *self) {
  delete self;
}

//  void QQmlDelegateModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel10classBeginEv(QQmlDelegateModel *self) {
  self->classBegin();
}

//  void QQmlDelegateModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel17componentCompleteEv(
    QQmlDelegateModel *self) {
  self->componentComplete();
}

//  QVariant QQmlDelegateModel::model() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QQmlDelegateModel5modelEv(
    const QQmlDelegateModel *self) {
  return new QVariant(self->model());
}

//  void QQmlDelegateModel::setModel(const QVariant &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel8setModelERK8QVariant(
    QQmlDelegateModel *self,
    const QVariant *a0) {
  self->setModel(*a0);
}

//  QQmlComponent *QQmlDelegateModel::delegate() const
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_ZNK17QQmlDelegateModel8delegateEv(
    const QQmlDelegateModel *self) {
  return self->delegate();
}

//  void QQmlDelegateModel::setDelegate(QQmlComponent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel11setDelegateEP13QQmlComponent(
    QQmlDelegateModel *self,
    QQmlComponent *a0) {
  self->setDelegate(a0);
}

//  QVariant QQmlDelegateModel::rootIndex() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QQmlDelegateModel9rootIndexEv(
    const QQmlDelegateModel *self) {
  return new QVariant(self->rootIndex());
}

//  void QQmlDelegateModel::setRootIndex(const QVariant &root)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel12setRootIndexERK8QVariant(
    QQmlDelegateModel *self,
    const QVariant *root) {
  self->setRootIndex(*root);
}

//  DelegateModelAccess QQmlDelegateModel::delegateModelAccess() const
extern "C" Q_DECL_EXPORT
QQmlDelegateModel::DelegateModelAccess ritual_ZNK17QQmlDelegateModel19delegateModelAccessEv(
    const QQmlDelegateModel *self) {
  return self->delegateModelAccess();
}

//  void QQmlDelegateModel::setDelegateModelAccess(DelegateModelAccess
//      delegateModelAccess)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel22setDelegateModelAccessENS_19DelegateModelAccessE(
    QQmlDelegateModel *self,
    QQmlDelegateModel::DelegateModelAccess delegateModelAccess) {
  self->setDelegateModelAccess(delegateModelAccess);
}

//  QVariant QQmlDelegateModel::modelIndex(int idx) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QQmlDelegateModel10modelIndexEi(
    const QQmlDelegateModel *self,
    int idx) {
  return new QVariant(self->modelIndex(idx));
}

//  QVariant QQmlDelegateModel::parentModelIndex() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK17QQmlDelegateModel16parentModelIndexEv(
    const QQmlDelegateModel *self) {
  return new QVariant(self->parentModelIndex());
}

//  int QQmlDelegateModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlDelegateModel5countEv(const QQmlDelegateModel *self) {
  return self->count();
}

//  bool QQmlDelegateModel::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlDelegateModel7isValidEv(const QQmlDelegateModel *self) {
  return self->isValid();
}

//  QObject *QQmlDelegateModel::object(int index,
//      QQmlIncubator::IncubationMode incubationMode)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlDelegateModel6objectEiN13QQmlIncubator14IncubationModeE(
    QQmlDelegateModel *self,
    int index,
    QQmlIncubator::IncubationMode incubationMode) {
  return self->object(index, incubationMode);
}

//  ReleaseFlags QQmlDelegateModel::release(QObject *object, ReusableFlag
//      reusableFlag)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQmlDelegateModel7releaseEP7QObjectN17QQmlInstanceModel12ReusableFlagE(
    QQmlDelegateModel *self,
    QObject *object,
    QQmlInstanceModel::ReusableFlag reusableFlag) {
  return static_cast<int>(self->release(object, reusableFlag).toInt());
}

//  void QQmlDelegateModel::cancel(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel6cancelEi(
    QQmlDelegateModel *self,
    int index) {
  self->cancel(index);
}

//  QVariant QQmlDelegateModel::variantValue(int index, const QString &role)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN17QQmlDelegateModel12variantValueEiRK7QString(
    QQmlDelegateModel *self,
    int index,
    const QString *role) {
  return new QVariant(self->variantValue(index, *role));
}

//  void QQmlDelegateModel::setWatchedRoles(const QList<QByteArray> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel15setWatchedRolesERK5QListI10QByteArrayE(
    QQmlDelegateModel *self,
    const QList<QByteArray> *roles) {
  self->setWatchedRoles(*roles);
}

//  QQmlIncubator::Status QQmlDelegateModel::incubationStatus(int index)
extern "C" Q_DECL_EXPORT
QQmlIncubator::Status ritual_ZN17QQmlDelegateModel16incubationStatusEi(
    QQmlDelegateModel *self,
    int index) {
  return self->incubationStatus(index);
}

//  void QQmlDelegateModel::drainReusableItemsPool(int maxPoolTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel22drainReusableItemsPoolEi(
    QQmlDelegateModel *self,
    int maxPoolTime) {
  self->drainReusableItemsPool(maxPoolTime);
}

//  int QQmlDelegateModel::poolSize()
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQmlDelegateModel8poolSizeEv(QQmlDelegateModel *self) {
  return self->poolSize();
}

//  int QQmlDelegateModel::indexOf(QObject *object, QObject *objectContext)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlDelegateModel7indexOfEP7QObjectS1_(
    const QQmlDelegateModel *self,
    QObject *object,
    QObject *objectContext) {
  return self->indexOf(object, objectContext);
}

//  QString QQmlDelegateModel::filterGroup() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQmlDelegateModel11filterGroupEv(
    const QQmlDelegateModel *self) {
  return new QString(self->filterGroup());
}

//  void QQmlDelegateModel::setFilterGroup(const QString &group)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel14setFilterGroupERK7QString(
    QQmlDelegateModel *self,
    const QString *group) {
  self->setFilterGroup(*group);
}

//  void QQmlDelegateModel::resetFilterGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel16resetFilterGroupEv(
    QQmlDelegateModel *self) {
  self->resetFilterGroup();
}

//  QQmlDelegateModelGroup *QQmlDelegateModel::items()
extern "C" Q_DECL_EXPORT
QQmlDelegateModelGroup *ritual_ZN17QQmlDelegateModel5itemsEv(
    QQmlDelegateModel *self) {
  return self->items();
}

//  QQmlDelegateModelGroup *QQmlDelegateModel::persistedItems()
extern "C" Q_DECL_EXPORT
QQmlDelegateModelGroup *ritual_ZN17QQmlDelegateModel14persistedItemsEv(
    QQmlDelegateModel *self) {
  return self->persistedItems();
}

//  QQmlListProperty<QQmlDelegateModelGroup> QQmlDelegateModel::groups()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQmlDelegateModelGroup> *ritual_ZN17QQmlDelegateModel6groupsEv(
    QQmlDelegateModel *self) {
  return new QQmlListProperty<QQmlDelegateModelGroup>(self->groups());
}

//  QObject *QQmlDelegateModel::parts()
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN17QQmlDelegateModel5partsEv(QQmlDelegateModel *self) {
  return self->parts();
}

//  const QAbstractItemModel *QQmlDelegateModel::abstractItemModel() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_ZNK17QQmlDelegateModel17abstractItemModelEv(
    const QQmlDelegateModel *self) {
  return self->abstractItemModel();
}

//  bool QQmlDelegateModel::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQmlDelegateModel5eventEP6QEvent(
    QQmlDelegateModel *self,
    QEvent *a0) {
  return self->event(a0);
}

//  QQmlDelegateModelAttached
//      *QQmlDelegateModel::qmlAttachedProperties(QObject *obj)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelAttached *ritual_ZN17QQmlDelegateModel21qmlAttachedPropertiesEP7QObject(
    QObject *obj) {
  return QQmlDelegateModel::qmlAttachedProperties(obj);
}

//  void QQmlDelegateModel::filterGroupChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel18filterGroupChangedEv(
    QQmlDelegateModel *self) {
  self->filterGroupChanged();
}

//  void QQmlDelegateModel::defaultGroupsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel20defaultGroupsChangedEv(
    QQmlDelegateModel *self) {
  self->defaultGroupsChanged();
}

//  void QQmlDelegateModel::rootIndexChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel16rootIndexChangedEv(
    QQmlDelegateModel *self) {
  self->rootIndexChanged();
}

//  void QQmlDelegateModel::delegateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel15delegateChangedEv(
    QQmlDelegateModel *self) {
  self->delegateChanged();
}

//  void QQmlDelegateModel::delegateModelAccessChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel26delegateModelAccessChangedEv(
    QQmlDelegateModel *self) {
  self->delegateModelAccessChanged();
}

//  void QQmlDelegateModel::modelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel12modelChangedEv(QQmlDelegateModel *self) {
  self->modelChanged();
}

//  void QQmlDelegateModel::_q_itemsChanged(int index, int count, const
//      QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel15_q_itemsChangedEiiRK5QListIiE(
    QQmlDelegateModel *self,
    int index,
    int count,
    const QList<int> *roles) {
  self->_q_itemsChanged(index, count, *roles);
}

//  void QQmlDelegateModel::_q_itemsInserted(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel16_q_itemsInsertedEii(
    QQmlDelegateModel *self,
    int index,
    int count) {
  self->_q_itemsInserted(index, count);
}

//  void QQmlDelegateModel::_q_itemsRemoved(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel15_q_itemsRemovedEii(
    QQmlDelegateModel *self,
    int index,
    int count) {
  self->_q_itemsRemoved(index, count);
}

//  void QQmlDelegateModel::_q_itemsMoved(int from, int to, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel13_q_itemsMovedEiii(
    QQmlDelegateModel *self,
    int from,
    int to,
    int count) {
  self->_q_itemsMoved(from, to, count);
}

//  void QQmlDelegateModel::_q_modelAboutToBeReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel22_q_modelAboutToBeResetEv(
    QQmlDelegateModel *self) {
  self->_q_modelAboutToBeReset();
}

//  void QQmlDelegateModel::_q_rowsInserted(const QModelIndex &a0, int a1,
//      int a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel15_q_rowsInsertedERK11QModelIndexii(
    QQmlDelegateModel *self,
    const QModelIndex *a0,
    int a1,
    int a2) {
  self->_q_rowsInserted(*a0, a1, a2);
}

//  void QQmlDelegateModel::_q_columnsInserted(const QModelIndex &a0, int a1,
//      int a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel18_q_columnsInsertedERK11QModelIndexii(
    QQmlDelegateModel *self,
    const QModelIndex *a0,
    int a1,
    int a2) {
  self->_q_columnsInserted(*a0, a1, a2);
}

//  void QQmlDelegateModel::_q_columnsRemoved(const QModelIndex &a0, int a1,
//      int a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel17_q_columnsRemovedERK11QModelIndexii(
    QQmlDelegateModel *self,
    const QModelIndex *a0,
    int a1,
    int a2) {
  self->_q_columnsRemoved(*a0, a1, a2);
}

//  void QQmlDelegateModel::_q_columnsMoved(const QModelIndex &a0, int a1,
//      int a2, const QModelIndex &a3, int a4)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel15_q_columnsMovedERK11QModelIndexiiS2_i(
    QQmlDelegateModel *self,
    const QModelIndex *a0,
    int a1,
    int a2,
    const QModelIndex *a3,
    int a4) {
  self->_q_columnsMoved(*a0, a1, a2, *a3, a4);
}

//  void QQmlDelegateModel::_q_rowsAboutToBeRemoved(const QModelIndex
//      &parent, int begin, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel23_q_rowsAboutToBeRemovedERK11QModelIndexii(
    QQmlDelegateModel *self,
    const QModelIndex *parent,
    int begin,
    int end) {
  self->_q_rowsAboutToBeRemoved(*parent, begin, end);
}

//  void QQmlDelegateModel::_q_rowsRemoved(const QModelIndex &a0, int a1, int
//      a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel14_q_rowsRemovedERK11QModelIndexii(
    QQmlDelegateModel *self,
    const QModelIndex *a0,
    int a1,
    int a2) {
  self->_q_rowsRemoved(*a0, a1, a2);
}

//  void QQmlDelegateModel::_q_rowsMoved(const QModelIndex &a0, int a1, int
//      a2, const QModelIndex &a3, int a4)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel12_q_rowsMovedERK11QModelIndexiiS2_i(
    QQmlDelegateModel *self,
    const QModelIndex *a0,
    int a1,
    int a2,
    const QModelIndex *a3,
    int a4) {
  self->_q_rowsMoved(*a0, a1, a2, *a3, a4);
}

//  void QQmlDelegateModel::_q_dataChanged(const QModelIndex &a0, const
//      QModelIndex &a1, const QList<int> &a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel14_q_dataChangedERK11QModelIndexS2_RK5QListIiE(
    QQmlDelegateModel *self,
    const QModelIndex *a0,
    const QModelIndex *a1,
    const QList<int> *a2) {
  self->_q_dataChanged(*a0, *a1, *a2);
}

//  void QQmlDelegateModel::_q_layoutChanged(const
//      QList<QPersistentModelIndex> &a0,
//      QAbstractItemModel::LayoutChangeHint a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel16_q_layoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE(
    QQmlDelegateModel *self,
    const QList<QPersistentModelIndex> *a0,
    QAbstractItemModel::LayoutChangeHint a1) {
  self->_q_layoutChanged(*a0, a1);
}

//  void QQmlDelegateModel::handleModelReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel16handleModelResetEv(
    QQmlDelegateModel *self) {
  self->handleModelReset();
}

//  bool QQmlDelegateModel::isDescendantOf(const QPersistentModelIndex &desc,
//      const QList<QPersistentModelIndex> &parents) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQmlDelegateModel14isDescendantOfERK21QPersistentModelIndexRK5QListIS0_E(
    const QQmlDelegateModel *self,
    const QPersistentModelIndex *desc,
    const QList<QPersistentModelIndex> *parents) {
  return self->isDescendantOf(*desc, *parents);
}

//  QQmlDelegateModel as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQmlDelegateModel_QQmlParserStatus(
    QQmlDelegateModel *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQmlDelegateModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlDelegateModel(
    QQmlDelegateModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlDelegateModel *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlDelegateModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlDelegateModel() {
  return &QQmlDelegateModel::staticMetaObject;
}

//  void QQmlDelegateModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlDelegateModel10classBeginEv(
    QQmlDelegateModel *self) {
  self->QQmlDelegateModel::classBegin();
}

//  void QQmlDelegateModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlDelegateModel17componentCompleteEv(
    QQmlDelegateModel *self) {
  self->QQmlDelegateModel::componentComplete();
}

//  int QQmlDelegateModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK17QQmlDelegateModel5countEv(
    const QQmlDelegateModel *self) {
  return self->QQmlDelegateModel::count();
}

//  bool QQmlDelegateModel::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QQmlDelegateModel7isValidEv(
    const QQmlDelegateModel *self) {
  return self->QQmlDelegateModel::isValid();
}

//  QObject *QQmlDelegateModel::object(int index,
//      QQmlIncubator::IncubationMode incubationMode)
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZN17QQmlDelegateModel6objectEiN13QQmlIncubator14IncubationModeE(
    QQmlDelegateModel *self,
    int index,
    QQmlIncubator::IncubationMode incubationMode) {
  return self->QQmlDelegateModel::object(index, incubationMode);
}

//  ReleaseFlags QQmlDelegateModel::release(QObject *object, ReusableFlag
//      reusableFlag)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN17QQmlDelegateModel7releaseEP7QObjectN17QQmlInstanceModel12ReusableFlagE(
    QQmlDelegateModel *self,
    QObject *object,
    QQmlInstanceModel::ReusableFlag reusableFlag) {
  return static_cast<int>(
      self->QQmlDelegateModel::release(
          object,
          reusableFlag).toInt());
}

//  void QQmlDelegateModel::cancel(int index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlDelegateModel6cancelEi(
    QQmlDelegateModel *self,
    int index) {
  self->QQmlDelegateModel::cancel(index);
}

//  QVariant QQmlDelegateModel::variantValue(int index, const QString &role)
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZN17QQmlDelegateModel12variantValueEiRK7QString(
    QQmlDelegateModel *self,
    int index,
    const QString *role) {
  return new QVariant(self->QQmlDelegateModel::variantValue(index, *role));
}

//  QQmlIncubator::Status QQmlDelegateModel::incubationStatus(int index)
extern "C" Q_DECL_EXPORT
QQmlIncubator::Status ritual_own_ZN17QQmlDelegateModel16incubationStatusEi(
    QQmlDelegateModel *self,
    int index) {
  return self->QQmlDelegateModel::incubationStatus(index);
}

//  void QQmlDelegateModel::drainReusableItemsPool(int maxPoolTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlDelegateModel22drainReusableItemsPoolEi(
    QQmlDelegateModel *self,
    int maxPoolTime) {
  self->QQmlDelegateModel::drainReusableItemsPool(maxPoolTime);
}

//  int QQmlDelegateModel::poolSize()
extern "C" Q_DECL_EXPORT
int ritual_own_ZN17QQmlDelegateModel8poolSizeEv(QQmlDelegateModel *self) {
  return self->QQmlDelegateModel::poolSize();
}

//  int QQmlDelegateModel::indexOf(QObject *object, QObject *objectContext)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK17QQmlDelegateModel7indexOfEP7QObjectS1_(
    const QQmlDelegateModel *self,
    QObject *object,
    QObject *objectContext) {
  return self->QQmlDelegateModel::indexOf(object, objectContext);
}

//  const QAbstractItemModel *QQmlDelegateModel::abstractItemModel() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_own_ZNK17QQmlDelegateModel17abstractItemModelEv(
    const QQmlDelegateModel *self) {
  return self->QQmlDelegateModel::abstractItemModel();
}

//  bool QQmlDelegateModel::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QQmlDelegateModel5eventEP6QEvent(
    QQmlDelegateModel *self,
    QEvent *a0) {
  return self->QQmlDelegateModel::event(a0);
}

//  a QQmlListProperty<QQmlDelegateModelGroup> a ritual of QQmlDelegateModel
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlDelegateModel__QQmlListProperty_QQmlDelegateModelGroup(
    QQmlListProperty<QQmlDelegateModelGroup> *self) {
  delete self;
}

//  static QQmlDelegateModel
//      *QQmlDelegateModel::createForView<QQuickRepeater,
//      QQuickRepeaterPrivate>(QQuickRepeater *q, QQuickRepeaterPrivate *d)
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZN17QQmlDelegateModel13createForViewI14QQuickRepeater21QQuickRepeaterPrivateEEPS_PT_PT0_(
    QQuickRepeater *q,
    QQuickRepeaterPrivate *d) {
  return QQmlDelegateModel::createForView<QQuickRepeater, QQuickRepeaterPrivate>(q, d);
}

//  static QQmlDelegateModel
//      *QQmlDelegateModel::createForView<QQuickItemView,
//      QQuickItemViewPrivate>(QQuickItemView *q, QQuickItemViewPrivate *d)
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZN17QQmlDelegateModel13createForViewI14QQuickItemView21QQuickItemViewPrivateEEPS_PT_PT0_(
    QQuickItemView *q,
    QQuickItemViewPrivate *d) {
  return QQmlDelegateModel::createForView<QQuickItemView, QQuickItemViewPrivate>(q, d);
}

//  static QQmlDelegateModel
//      *QQmlDelegateModel::createForView<QQmlInstantiator,
//      QQmlInstantiatorPrivate>(QQmlInstantiator *q, QQmlInstantiatorPrivate
//      *d)
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZN17QQmlDelegateModel13createForViewI16QQmlInstantiator23QQmlInstantiatorPrivateEEPS_PT_PT0_(
    QQmlInstantiator *q,
    QQmlInstantiatorPrivate *d) {
  return QQmlDelegateModel::createForView<QQmlInstantiator, QQmlInstantiatorPrivate>(q, d);
}

//  static void QQmlDelegateModel::applyDelegateChangeOnView<QQuickRepeater,
//      QQuickRepeaterPrivate>(QQuickRepeater *q, QQuickRepeaterPrivate *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel25applyDelegateChangeOnViewI14QQuickRepeater21QQuickRepeaterPrivateEEvPT_PT0_(
    QQuickRepeater *q,
    QQuickRepeaterPrivate *d) {
  QQmlDelegateModel::applyDelegateChangeOnView<QQuickRepeater, QQuickRepeaterPrivate>(q, d);
}

//  static void QQmlDelegateModel::applyDelegateChangeOnView<QQuickItemView,
//      QQuickItemViewPrivate>(QQuickItemView *q, QQuickItemViewPrivate *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel25applyDelegateChangeOnViewI14QQuickItemView21QQuickItemViewPrivateEEvPT_PT0_(
    QQuickItemView *q,
    QQuickItemViewPrivate *d) {
  QQmlDelegateModel::applyDelegateChangeOnView<QQuickItemView, QQuickItemViewPrivate>(q, d);
}

//  static void
//      QQmlDelegateModel::applyDelegateModelAccessChangeOnView<QQuickRepeater,
//      QQuickRepeaterPrivate>(QQuickRepeater *q, QQuickRepeaterPrivate *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel36applyDelegateModelAccessChangeOnViewI14QQuickRepeater21QQuickRepeaterPrivateEEvPT_PT0_(
    QQuickRepeater *q,
    QQuickRepeaterPrivate *d) {
  QQmlDelegateModel::applyDelegateModelAccessChangeOnView<QQuickRepeater, QQuickRepeaterPrivate>(q, d);
}

//  static void
//      QQmlDelegateModel::applyDelegateModelAccessChangeOnView<QQuickItemView,
//      QQuickItemViewPrivate>(QQuickItemView *q, QQuickItemViewPrivate *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlDelegateModel36applyDelegateModelAccessChangeOnViewI14QQuickItemView21QQuickItemViewPrivateEEvPT_PT0_(
    QQuickItemView *q,
    QQuickItemViewPrivate *d) {
  QQmlDelegateModel::applyDelegateModelAccessChangeOnView<QQuickItemView, QQuickItemViewPrivate>(q, d);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  void QQmlDelegateModel::setWatchedRoles(const QList<QByteArray> &roles)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQmlDelegateModel15setWatchedRolesERK5QListI10QByteArrayE(
    QQmlDelegateModel *self,
    const QList<QByteArray> *roles) {
  self->QQmlDelegateModel::setWatchedRoles(*roles);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
