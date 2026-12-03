//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldmlistaccessordata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmldmlistaccessordata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmladaptormodel_p.h>
#include <QtQmlModels/private/qqmldmabstractitemmodeldata_p.h>
#include <QtQmlModels/private/qqmldmlistaccessordata_p.h>
#include <QtQmlModels/private/qqmldmobjectdata_p.h>
#include <QtQmlModels/private/qqmldmlistaccessordata_p.h>
#include <QtQmlModels/private/qqmladaptormodelenginedata_p.h>
#include <QtQmlModels/private/qqmldmlistaccessordata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmladaptormodel.cpp, line 13, as _ZN16QQmlAdaptorModel9AccessorsD2Ev
inline QQmlAdaptorModel::Accessors::~Accessors()
{
}

//  from ../qtdeclarative/src/qmlmodels/qqmldmlistaccessordata.cpp, line 59, as _ZNK23VDMListDelegateDataType14emitAllSignalsEP22QQmlDMListAccessorData
inline void VDMListDelegateDataType::emitAllSignals(QQmlDMListAccessorData *accessor) const
{
    for (int i = propertyOffset, end = propertyCount(); i != end; ++i)
        QMetaObject::activate(accessor, this, i - propertyOffset, nullptr);
    emit accessor->modelDataChanged();
}

//  from ../qtdeclarative/src/qmlmodels/qqmladaptormodelenginedata.cpp, line 10, as _ZN26QQmlAdaptorModelEngineDataC1EPN3QV415ExecutionEngineE
inline QQmlAdaptorModelEngineData::QQmlAdaptorModelEngineData(QV4::ExecutionEngine *v4)
    : v4(v4)
{
    QV4::Scope scope(v4);
    QV4::ScopedObject proto(scope, v4->newObject());
    proto->defineAccessorProperty(QStringLiteral("index"), get_index, nullptr);
    proto->defineAccessorProperty(
                QStringLiteral("modelData"),
                QQmlDMListAccessorData::get_modelData, QQmlDMListAccessorData::set_modelData);
    proto->defineAccessorProperty(
                QString(),
                QQmlDMListAccessorData::get_modelData, QQmlDMListAccessorData::set_modelData);
    listItemProto.set(v4, proto);
}

//  from ../qtdeclarative/src/qmlmodels/qqmldmlistaccessordata.cpp, line 37, as _ZN22QQmlDMListAccessorData8setValueERK7QStringRK8QVariant
inline void QQmlDMListAccessorData::setValue(const QString &role, const QVariant &value)
{
    // Used only for initialization of the cached data. Does not have to emit change signals.
    Q_ASSERT(!cachedDataClean);

    if (role == QLatin1String("modelData") || role.isEmpty())
        cachedData = value;
    else
        VDMListDelegateDataType::setValue(&cachedData, role, value);
}

//  from ../qtdeclarative/src/qmlmodels/qqmldmlistaccessordata.cpp, line 20, as _ZN22QQmlDMListAccessorDataD1Ev
inline QQmlDMListAccessorData::~QQmlDMListAccessorData()
{
    QObjectPrivate *d = QObjectPrivate::get(this);
    static_cast<VDMListDelegateDataType *>(d->metaObject)->release();
    d->metaObject = nullptr;
}
//  -----------------------------------------------------------------------

//  A QQmlDMListAccessorData that Python can take functions over in. Every QQmlDMListAccessorData
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_delegate_model)
typedef QV4::ReturnedValue (*CuteQQmlDMListAccessorDataCall0)(const void *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlDMListAccessorDataCall1)(const void *, const QString *, const QVariant *, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef bool (*CuteQQmlDMListAccessorDataCall2)(const void *, const QQmlAdaptorModel *, int, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
typedef void (*CuteQQmlDMListAccessorDataCall3)(const void *, int, int, int, bool, int *);
#endif  // QT_CONFIG(qml_delegate_model)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlDMListAccessorDataCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlDMListAccessorDataCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDMListAccessorDataCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDMListAccessorDataCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDMListAccessorDataCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDMListAccessorDataCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlDMListAccessorDataCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlDMListAccessorData : public QQmlDMListAccessorData {
public:
  using QQmlDMListAccessorData::QQmlDMListAccessorData;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN21QQmlDelegateModelItem3getEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN21QQmlDelegateModelItem8setValueERK7QStringRK8QVariant")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN21QQmlDelegateModelItem12resolveIndexERK16QQmlAdaptorModeli")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
    if (!std::strcmp(key, "_ZN21QQmlDelegateModelItem13setModelIndexEiiib")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_delegate_model)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(qml_delegate_model)
  //  QV4::ReturnedValue QQmlDMListAccessorData::get()
  QV4::ReturnedValue get() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall0 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall0>(taken[0]);
      QV4::ReturnedValue given = call(this, &handled);
      if (handled) return given;
    }
    return QQmlDMListAccessorData::get();
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  void QQmlDMListAccessorData::setValue(const QString &role, const
  //      QVariant &value)
  void setValue(const QString &role, const QVariant &value) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall1 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall1>(taken[1]);
      call(this, &role, &value, &handled);
      if (handled) return;
    }
    QQmlDMListAccessorData::setValue(role, value);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  bool QQmlDMListAccessorData::resolveIndex(const QQmlAdaptorModel
  //      &model, int idx)
  bool resolveIndex(const QQmlAdaptorModel &model, int idx) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall2 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall2>(taken[2]);
      bool given = call(this, &model, idx, &handled);
      if (handled) return given;
    }
    return QQmlDMListAccessorData::resolveIndex(model, idx);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if QT_CONFIG(qml_delegate_model)
  //  void QQmlDelegateModelItem::setModelIndex(int idx, int newRow, int
  //      newColumn, bool alwaysEmit)
  void setModelIndex(
      int idx,
      int newRow,
      int newColumn,
      bool alwaysEmit) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall3 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall3>(taken[3]);
      call(this, idx, newRow, newColumn, alwaysEmit, &handled);
      if (handled) return;
    }
    QQmlDelegateModelItem::setModelIndex(idx, newRow, newColumn, alwaysEmit);
  }
#endif  // QT_CONFIG(qml_delegate_model)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall4 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall4>(taken[4]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall5 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall5>(taken[5]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall6 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall7 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall8 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall9 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQmlDMListAccessorDataCall10 call = reinterpret_cast<CuteQQmlDMListAccessorDataCall10>(taken[10]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlDMListAccessorData::metaObject();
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
    return QQmlDMListAccessorData::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlDMListAccessorData::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQmlDMListAccessorData10metaObjectEv(
    const QQmlDMListAccessorData *self) {
  return self->metaObject();
}

//  void *QQmlDMListAccessorData::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQmlDMListAccessorData11qt_metacastEPKc(
    QQmlDMListAccessorData *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlDMListAccessorData::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQmlDMListAccessorData11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlDMListAccessorData *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QQmlDMListAccessorData::~QQmlDMListAccessorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlDMListAccessorDataD1Ev(QQmlDMListAccessorData *self) {
  delete self;
}

//  QVariant QQmlDMListAccessorData::modelData() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QQmlDMListAccessorData9modelDataEv(
    const QQmlDMListAccessorData *self) {
  return new QVariant(self->modelData());
}

//  QV4::ReturnedValue QQmlDMListAccessorData::get()
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN22QQmlDMListAccessorData3getEv(
    QQmlDMListAccessorData *self) {
  return self->get();
}

//  void QQmlDMListAccessorData::setValue(const QString &role, const QVariant
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlDMListAccessorData8setValueERK7QStringRK8QVariant(
    QQmlDMListAccessorData *self,
    const QString *role,
    const QVariant *value) {
  self->setValue(*role, *value);
}

//  bool QQmlDMListAccessorData::resolveIndex(const QQmlAdaptorModel &model,
//      int idx)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQmlDMListAccessorData12resolveIndexERK16QQmlAdaptorModeli(
    QQmlDMListAccessorData *self,
    const QQmlAdaptorModel *model,
    int idx) {
  return self->resolveIndex(*model, idx);
}

//  void QQmlDMListAccessorData::modelDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQmlDMListAccessorData16modelDataChangedEv(
    QQmlDMListAccessorData *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQmlDMListAccessorData")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "modelDataChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "modelDataChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQQmlDMListAccessorData, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlDMListAccessorData(
    QQmlDMListAccessorData *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlDMListAccessorData *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlDMListAccessorData, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlDMListAccessorData() {
  return &QQmlDMListAccessorData::staticMetaObject;
}

//  void QQmlDMListAccessorData::setValue(const QString &role, const QVariant
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQmlDMListAccessorData8setValueERK7QStringRK8QVariant(
    QQmlDMListAccessorData *self,
    const QString *role,
    const QVariant *value) {
  self->QQmlDMListAccessorData::setValue(*role, *value);
}

#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)

//  reads the data member QVariant QQmlDMListAccessorData::cachedData
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQmlDMListAccessorData10cachedData(
    QQmlDMListAccessorData *self) {
  return &self->cachedData;
}

//  writes the data member QVariant QQmlDMListAccessorData::cachedData
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlDMListAccessorData10cachedData(
    QQmlDMListAccessorData *self,
    const QVariant *value) {
  self->cachedData = *value;
}

//  reads the data member bool QQmlDMListAccessorData::cachedDataClean
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQmlDMListAccessorData15cachedDataClean(
    QQmlDMListAccessorData *self) {
  return self->cachedDataClean;
}

//  writes the data member bool QQmlDMListAccessorData::cachedDataClean
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlDMListAccessorData15cachedDataClean(
    QQmlDMListAccessorData *self,
    bool value) {
  self->cachedDataClean = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
