//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlinstantiator_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_object_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlinstantiator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlinstantiator_p_p.h>
#include <QtQmlModels/private/qqmlchangeset_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQmlInstantiatorPrivate that Python can take functions over in. Every QQmlInstantiatorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlInstantiatorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlInstantiatorPrivate : public QQmlInstantiatorPrivate {
public:
  using QQmlInstantiatorPrivate::QQmlInstantiatorPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlInstantiatorPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlInstantiatorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlInstantiator *QQmlInstantiatorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlInstantiator *ritual_ZN23QQmlInstantiatorPrivate6q_funcEv(
    QQmlInstantiatorPrivate *self) {
  return self->q_func();
}

//  const QQmlInstantiator *QQmlInstantiatorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlInstantiator *ritual_ZNK23QQmlInstantiatorPrivate6q_funcEv(
    const QQmlInstantiatorPrivate *self) {
  return self->q_func();
}

//  QQmlInstantiatorPrivate::QQmlInstantiatorPrivate()
extern "C" Q_DECL_EXPORT
QQmlInstantiatorPrivate *ritual_ZN23QQmlInstantiatorPrivateC1Ev() {
  return new CuteQQmlInstantiatorPrivate();
}

//  void QQmlInstantiatorPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlInstantiatorPrivate5clearEv(
    QQmlInstantiatorPrivate *self) {
  self->clear();
}

//  void QQmlInstantiatorPrivate::regenerate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlInstantiatorPrivate10regenerateEv(
    QQmlInstantiatorPrivate *self) {
  self->regenerate();
}

//  void QQmlInstantiatorPrivate::_q_createdItem(int a0, QObject *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlInstantiatorPrivate14_q_createdItemEiP7QObject(
    QQmlInstantiatorPrivate *self,
    int a0,
    QObject *a1) {
  self->_q_createdItem(a0, a1);
}

//  void QQmlInstantiatorPrivate::_q_modelUpdated(const QQmlChangeSet &a0,
//      bool a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlInstantiatorPrivate15_q_modelUpdatedERK13QQmlChangeSetb(
    QQmlInstantiatorPrivate *self,
    const QQmlChangeSet *a0,
    bool a1) {
  self->_q_modelUpdated(*a0, a1);
}

//  QObject *QQmlInstantiatorPrivate::modelObject(int index, bool async)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN23QQmlInstantiatorPrivate11modelObjectEib(
    QQmlInstantiatorPrivate *self,
    int index,
    bool async) {
  return self->modelObject(index, async);
}

//  QQmlInstantiatorPrivate *QQmlInstantiatorPrivate::get(QQmlInstantiator
//      *instantiator)
extern "C" Q_DECL_EXPORT
QQmlInstantiatorPrivate *ritual_ZN23QQmlInstantiatorPrivate3getEP16QQmlInstantiator(
    QQmlInstantiator *instantiator) {
  return QQmlInstantiatorPrivate::get(instantiator);
}

//  const QQmlInstantiatorPrivate *QQmlInstantiatorPrivate::get(const
//      QQmlInstantiator *instantiator)
extern "C" Q_DECL_EXPORT
const QQmlInstantiatorPrivate *ritual_ZN23QQmlInstantiatorPrivate3getEPK16QQmlInstantiator(
    const QQmlInstantiator *instantiator) {
  return QQmlInstantiatorPrivate::get(instantiator);
}

//  void QQmlInstantiatorPrivate::connectModel(QQmlInstantiator *q,
//      QQmlDelegateModelPointer *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlInstantiatorPrivate12connectModelEP16QQmlInstantiatorP24QQmlDelegateModelPointer(
    QQmlInstantiatorPrivate *self,
    QQmlInstantiator *q,
    QQmlDelegateModelPointer *model) {
  self->connectModel(q, model);
}

//  void QQmlInstantiatorPrivate::disconnectModel(QQmlInstantiator *q,
//      QQmlDelegateModelPointer *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlInstantiatorPrivate15disconnectModelEP16QQmlInstantiatorP24QQmlDelegateModelPointer(
    QQmlInstantiatorPrivate *self,
    QQmlInstantiator *q,
    QQmlDelegateModelPointer *model) {
  self->disconnectModel(q, model);
}

#endif  // QT_CONFIG(qml_object_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_object_model)

//  reads the data member QQmlComponent * QQmlInstantiatorPrivate::delegate
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_23QQmlInstantiatorPrivate8delegate(
    QQmlInstantiatorPrivate *self) {
  return self->delegate;
}

//  writes the data member QQmlComponent * QQmlInstantiatorPrivate::delegate
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate8delegate(
    QQmlInstantiatorPrivate *self,
    QQmlComponent *value) {
  self->delegate = value;
}

//  reads the data member int QQmlInstantiatorPrivate::requestedIndex
extern "C" Q_DECL_EXPORT
int ritual_get_23QQmlInstantiatorPrivate14requestedIndex(
    QQmlInstantiatorPrivate *self) {
  return self->requestedIndex;
}

//  writes the data member int QQmlInstantiatorPrivate::requestedIndex
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate14requestedIndex(
    QQmlInstantiatorPrivate *self,
    int value) {
  self->requestedIndex = value;
}

//  reads the data member bool QQmlInstantiatorPrivate::componentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlInstantiatorPrivate17componentComplete(
    QQmlInstantiatorPrivate *self) {
  return self->componentComplete;
}

//  writes the data member bool QQmlInstantiatorPrivate::componentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate17componentComplete(
    QQmlInstantiatorPrivate *self,
    bool value) {
  self->componentComplete = value;
}

//  reads the data member bool QQmlInstantiatorPrivate::active
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlInstantiatorPrivate6active(
    QQmlInstantiatorPrivate *self) {
  return self->active;
}

//  writes the data member bool QQmlInstantiatorPrivate::active
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate6active(
    QQmlInstantiatorPrivate *self,
    bool value) {
  self->active = value;
}

//  reads the data member bool QQmlInstantiatorPrivate::async
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlInstantiatorPrivate5async(
    QQmlInstantiatorPrivate *self) {
  return self->async;
}

//  writes the data member bool QQmlInstantiatorPrivate::async
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate5async(
    QQmlInstantiatorPrivate *self,
    bool value) {
  self->async = value;
}

//  reads the data member bool QQmlInstantiatorPrivate::ownModel
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlInstantiatorPrivate8ownModel(
    QQmlInstantiatorPrivate *self) {
  return self->ownModel;
}

//  writes the data member bool QQmlInstantiatorPrivate::ownModel
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate8ownModel(
    QQmlInstantiatorPrivate *self,
    bool value) {
  self->ownModel = value;
}

//  reads the data member QQmlDelegateModel::DelegateModelAccess
//      QQmlInstantiatorPrivate::delegateModelAccess
extern "C" Q_DECL_EXPORT
QQmlDelegateModel::DelegateModelAccess ritual_get_23QQmlInstantiatorPrivate19delegateModelAccess(
    QQmlInstantiatorPrivate *self) {
  return self->delegateModelAccess;
}

//  writes the data member QQmlDelegateModel::DelegateModelAccess
//      QQmlInstantiatorPrivate::delegateModelAccess
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate19delegateModelAccess(
    QQmlInstantiatorPrivate *self,
    QQmlDelegateModel::DelegateModelAccess value) {
  self->delegateModelAccess = value;
}

#endif  // QT_CONFIG(qml_object_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_object_model)

//  reads the data member QPointer<QQmlInstanceModel>
//      QQmlInstantiatorPrivate::model
extern "C" Q_DECL_EXPORT
QQmlInstanceModel *ritual_get_23QQmlInstantiatorPrivate5model(
    QQmlInstantiatorPrivate *self) {
  return (self->model).data();
}

//  writes the data member QPointer<QQmlInstanceModel>
//      QQmlInstantiatorPrivate::model
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlInstantiatorPrivate5model(
    QQmlInstantiatorPrivate *self,
    QQmlInstanceModel *value) {
  self->model = QPointer<QQmlInstanceModel>(value);
}

#endif  // QT_CONFIG(qml_object_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_object_model)

//  a Python function taken by a CuteQQmlInstantiatorPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlInstantiatorPrivate(
    QQmlInstantiatorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlInstantiatorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlInstantiatorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlInstantiatorPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlInstantiatorPrivate>());
}

#endif  // QT_CONFIG(qml_object_model)
#endif  // QT_CONFIG(qml_delegate_model)
