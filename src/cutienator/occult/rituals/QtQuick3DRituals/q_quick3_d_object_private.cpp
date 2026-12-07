//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dobject_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>
#include <QtQuick3D/QQuick3DObject>

//  A QQuick3DObjectPrivate that Python can take functions over in. Every QQuick3DObjectPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuick3DObjectPrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuick3DObjectPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuick3DObjectPrivate : public QQuick3DObjectPrivate {
public:
  using QQuick3DObjectPrivate::QQuick3DObjectPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QQuick3DObjectPrivate12updatePolishEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuick3DObjectPrivate::updatePolish()
  void updatePolish() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DObjectPrivateCall0 call = reinterpret_cast<CuteQQuick3DObjectPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObjectPrivate::updatePolish();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DObjectPrivateCall1 call = reinterpret_cast<CuteQQuick3DObjectPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuick3DObject *QQuick3DObjectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_ZN21QQuick3DObjectPrivate6q_funcEv(
    QQuick3DObjectPrivate *self) {
  return self->q_func();
}

//  const QQuick3DObject *QQuick3DObjectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuick3DObject *ritual_ZNK21QQuick3DObjectPrivate6q_funcEv(
    const QQuick3DObjectPrivate *self) {
  return self->q_func();
}

//  QQuick3DObjectPrivate *QQuick3DObjectPrivate::get(QQuick3DObject *item)
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate *ritual_ZN21QQuick3DObjectPrivate3getEP14QQuick3DObject(
    QQuick3DObject *item) {
  return QQuick3DObjectPrivate::get(item);
}

//  const QQuick3DObjectPrivate *QQuick3DObjectPrivate::get(const
//      QQuick3DObject *item)
extern "C" Q_DECL_EXPORT
const QQuick3DObjectPrivate *ritual_ZN21QQuick3DObjectPrivate3getEPK14QQuick3DObject(
    const QQuick3DObject *item) {
  return QQuick3DObjectPrivate::get(item);
}

//  QSSGRenderGraphObject
//      *QQuick3DObjectPrivate::updateSpatialNode(QQuick3DObject *o,
//      QSSGRenderGraphObject *n)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN21QQuick3DObjectPrivate17updateSpatialNodeEP14QQuick3DObjectP21QSSGRenderGraphObject(
    QQuick3DObject *o,
    QSSGRenderGraphObject *n) {
  return QQuick3DObjectPrivate::updateSpatialNode(o, n);
}

//  QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t, FlagsT f)
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate *ritual_ZN21QQuick3DObjectPrivateC1EN21QSSGRenderGraphObject4TypeEj(
    QQuick3DObjectPrivate::Type t,
    QQuick3DObjectPrivate::FlagsT f) {
  return new CuteQQuick3DObjectPrivate(t, f);
}

//  QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t, Flags f)
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate *ritual_ZN21QQuick3DObjectPrivateC1EN21QSSGRenderGraphObject4TypeENS_5FlagsE(
    QQuick3DObjectPrivate::Type t,
    QQuick3DObjectPrivate::Flags f) {
  return new CuteQQuick3DObjectPrivate(t, f);
}

//  QQuick3DObjectPrivate::QQuick3DObjectPrivate(Type t)
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate *ritual_ZN21QQuick3DObjectPrivateC1EN21QSSGRenderGraphObject4TypeE(
    QQuick3DObjectPrivate::Type t) {
  return new CuteQQuick3DObjectPrivate(t);
}

//  QQuick3DObjectPrivate::~QQuick3DObjectPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivateD1Ev(QQuick3DObjectPrivate *self) {
  delete self;
}

//  void QQuick3DObjectPrivate::init(QQuick3DObject *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate4initEP14QQuick3DObject(
    QQuick3DObjectPrivate *self,
    QQuick3DObject *parent) {
  self->init(parent);
}

//  QQmlListProperty<QObject> QQuick3DObjectPrivate::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN21QQuick3DObjectPrivate4dataEv(
    QQuick3DObjectPrivate *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  QQmlListProperty<QObject> QQuick3DObjectPrivate::resources()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN21QQuick3DObjectPrivate9resourcesEv(
    QQuick3DObjectPrivate *self) {
  return new QQmlListProperty<QObject>(self->resources());
}

//  QQmlListProperty<QQuick3DObject> QQuick3DObjectPrivate::children()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuick3DObject> *ritual_ZN21QQuick3DObjectPrivate8childrenEv(
    QQuick3DObjectPrivate *self) {
  return new QQmlListProperty<QQuick3DObject>(self->children());
}

//  QQmlListProperty<QQuickState> QQuick3DObjectPrivate::states()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickState> *ritual_ZN21QQuick3DObjectPrivate6statesEv(
    QQuick3DObjectPrivate *self) {
  return new QQmlListProperty<QQuickState>(self->states());
}

//  QQmlListProperty<QQuickTransition> QQuick3DObjectPrivate::transitions()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickTransition> *ritual_ZN21QQuick3DObjectPrivate11transitionsEv(
    QQuick3DObjectPrivate *self) {
  return new QQmlListProperty<QQuickTransition>(self->transitions());
}

//  QString QQuick3DObjectPrivate::state() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQuick3DObjectPrivate5stateEv(
    const QQuick3DObjectPrivate *self) {
  return new QString(self->state());
}

//  void QQuick3DObjectPrivate::setState(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate8setStateERK7QString(
    QQuick3DObjectPrivate *self,
    const QString *a0) {
  self->setState(*a0);
}

//  void QQuick3DObjectPrivate::data_append(QQmlListProperty<QObject> *a0,
//      QObject *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate11data_appendEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *a0,
    QObject *a1) {
  QQuick3DObjectPrivate::data_append(a0, a1);
}

//  qsizetype QQuick3DObjectPrivate::data_count(QQmlListProperty<QObject>
//      *a0)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN21QQuick3DObjectPrivate10data_countEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  return QQuick3DObjectPrivate::data_count(a0);
}

//  QObject *QQuick3DObjectPrivate::data_at(QQmlListProperty<QObject> *a0,
//      qsizetype a1)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN21QQuick3DObjectPrivate7data_atEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *a0,
    qsizetype a1) {
  return QQuick3DObjectPrivate::data_at(a0, a1);
}

//  void QQuick3DObjectPrivate::data_clear(QQmlListProperty<QObject> *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate10data_clearEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  QQuick3DObjectPrivate::data_clear(a0);
}

//  QObject *QQuick3DObjectPrivate::resources_at(QQmlListProperty<QObject>
//      *a0, qsizetype a1)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN21QQuick3DObjectPrivate12resources_atEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *a0,
    qsizetype a1) {
  return QQuick3DObjectPrivate::resources_at(a0, a1);
}

//  void QQuick3DObjectPrivate::resources_append(QQmlListProperty<QObject>
//      *a0, QObject *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate16resources_appendEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *a0,
    QObject *a1) {
  QQuick3DObjectPrivate::resources_append(a0, a1);
}

//  qsizetype
//      QQuick3DObjectPrivate::resources_count(QQmlListProperty<QObject> *a0)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN21QQuick3DObjectPrivate15resources_countEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  return QQuick3DObjectPrivate::resources_count(a0);
}

//  void QQuick3DObjectPrivate::resources_clear(QQmlListProperty<QObject>
//      *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate15resources_clearEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *a0) {
  QQuick3DObjectPrivate::resources_clear(a0);
}

//  void
//      QQuick3DObjectPrivate::children_append(QQmlListProperty<QQuick3DObjec
//      t> *a0, QQuick3DObject *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate15children_appendEP16QQmlListPropertyI14QQuick3DObjectEPS1_(
    QQmlListProperty<QQuick3DObject> *a0,
    QQuick3DObject *a1) {
  QQuick3DObjectPrivate::children_append(a0, a1);
}

//  qsizetype
//      QQuick3DObjectPrivate::children_count(QQmlListProperty<QQuick3DObject
//      > *a0)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN21QQuick3DObjectPrivate14children_countEP16QQmlListPropertyI14QQuick3DObjectE(
    QQmlListProperty<QQuick3DObject> *a0) {
  return QQuick3DObjectPrivate::children_count(a0);
}

//  QQuick3DObject
//      *QQuick3DObjectPrivate::children_at(QQmlListProperty<QQuick3DObject>
//      *a0, qsizetype a1)
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_ZN21QQuick3DObjectPrivate11children_atEP16QQmlListPropertyI14QQuick3DObjectEx(
    QQmlListProperty<QQuick3DObject> *a0,
    qsizetype a1) {
  return QQuick3DObjectPrivate::children_at(a0, a1);
}

//  void
//      QQuick3DObjectPrivate::children_clear(QQmlListProperty<QQuick3DObject
//      > *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate14children_clearEP16QQmlListPropertyI14QQuick3DObjectE(
    QQmlListProperty<QQuick3DObject> *a0) {
  QQuick3DObjectPrivate::children_clear(a0);
}

//  void QQuick3DObjectPrivate::_q_resourceObjectDeleted(QObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate24_q_resourceObjectDeletedEP7QObject(
    QQuick3DObjectPrivate *self,
    QObject *a0) {
  self->_q_resourceObjectDeleted(a0);
}

//  void QQuick3DObjectPrivate::_q_cleanupContentItem2D()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate23_q_cleanupContentItem2DEv(
    QQuick3DObjectPrivate *self) {
  self->_q_cleanupContentItem2D();
}

//  quint64
//      QQuick3DObjectPrivate::_q_createJSWrapper(QQmlV4ExecutionEnginePtr
//      engine)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN21QQuick3DObjectPrivate18_q_createJSWrapperEPN3QV415ExecutionEngineE(
    QQuick3DObjectPrivate *self,
    QQmlV4ExecutionEnginePtr engine) {
  return self->_q_createJSWrapper(engine);
}

//  void
//      QQuick3DObjectPrivate::addItemChangeListener(QQuick3DObjectChangeList
//      ener *listener, ChangeTypes types)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate21addItemChangeListenerEP28QQuick3DObjectChangeListener6QFlagsINS_10ChangeTypeEE(
    QQuick3DObjectPrivate *self,
    QQuick3DObjectChangeListener *listener,
    int types) {
  self->addItemChangeListener(
      listener,
      QFlags<QQuick3DObjectPrivate::ChangeType>::fromInt(types));
}

//  void QQuick3DObjectPrivate::updateOrAddItemChangeListener(QQuick3DObjectC
//      hangeListener *listener, ChangeTypes types)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate29updateOrAddItemChangeListenerEP28QQuick3DObjectChangeListener6QFlagsINS_10ChangeTypeEE(
    QQuick3DObjectPrivate *self,
    QQuick3DObjectChangeListener *listener,
    int types) {
  self->updateOrAddItemChangeListener(
      listener,
      QFlags<QQuick3DObjectPrivate::ChangeType>::fromInt(types));
}

//  void QQuick3DObjectPrivate::removeItemChangeListener(QQuick3DObjectChange
//      Listener *a0, ChangeTypes types)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate24removeItemChangeListenerEP28QQuick3DObjectChangeListener6QFlagsINS_10ChangeTypeEE(
    QQuick3DObjectPrivate *self,
    QQuick3DObjectChangeListener *a0,
    int types) {
  self->removeItemChangeListener(
      a0,
      QFlags<QQuick3DObjectPrivate::ChangeType>::fromInt(types));
}

//  QQuickStateGroup *QQuick3DObjectPrivate::_states()
extern "C" Q_DECL_EXPORT
QQuickStateGroup *ritual_ZN21QQuick3DObjectPrivate7_statesEv(
    QQuick3DObjectPrivate *self) {
  return self->_states();
}

//  QString QQuick3DObjectPrivate::dirtyToString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQuick3DObjectPrivate13dirtyToStringEv(
    const QQuick3DObjectPrivate *self) {
  return new QString(self->dirtyToString());
}

//  void QQuick3DObjectPrivate::dirty(DirtyType a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate5dirtyENS_9DirtyTypeE(
    QQuick3DObjectPrivate *self,
    QQuick3DObjectPrivate::DirtyType a0) {
  self->dirty(a0);
}

//  void QQuick3DObjectPrivate::addToDirtyList()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate14addToDirtyListEv(
    QQuick3DObjectPrivate *self) {
  self->addToDirtyList();
}

//  void QQuick3DObjectPrivate::removeFromDirtyList()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate19removeFromDirtyListEv(
    QQuick3DObjectPrivate *self) {
  self->removeFromDirtyList();
}

//  bool QQuick3DObjectPrivate::hasFlag(Flags flag)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuick3DObjectPrivate7hasFlagENS_5FlagsE(
    QQuick3DObjectPrivate *self,
    QQuick3DObjectPrivate::Flags flag) {
  return self->hasFlag(flag);
}

//  void QQuick3DObjectPrivate::setCulled(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate9setCulledEb(
    QQuick3DObjectPrivate *self,
    bool a0) {
  self->setCulled(a0);
}

//  void QQuick3DObjectPrivate::addChild(QQuick3DObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate8addChildEP14QQuick3DObject(
    QQuick3DObjectPrivate *self,
    QQuick3DObject *a0) {
  self->addChild(a0);
}

//  void QQuick3DObjectPrivate::removeChild(QQuick3DObject *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate11removeChildEP14QQuick3DObject(
    QQuick3DObjectPrivate *self,
    QQuick3DObject *a0) {
  self->removeChild(a0);
}

//  void QQuick3DObjectPrivate::siblingOrderChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate19siblingOrderChangedEv(
    QQuick3DObjectPrivate *self) {
  self->siblingOrderChanged();
}

//  void QQuick3DObjectPrivate::refSceneManager(QQuick3DSceneManager &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate15refSceneManagerER20QQuick3DSceneManager(
    QQuick3DObjectPrivate *self,
    QQuick3DSceneManager *a0) {
  self->refSceneManager(*a0);
}

//  void QQuick3DObjectPrivate::derefSceneManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate17derefSceneManagerEv(
    QQuick3DObjectPrivate *self) {
  self->derefSceneManager();
}

//  void QQuick3DObjectPrivate::refSceneManager(QQuick3DObject *obj,
//      QQuick3DSceneManager &mgr)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate15refSceneManagerEP14QQuick3DObjectR20QQuick3DSceneManager(
    QQuick3DObject *obj,
    QQuick3DSceneManager *mgr) {
  QQuick3DObjectPrivate::refSceneManager(obj, *mgr);
}

//  void QQuick3DObjectPrivate::derefSceneManager(QQuick3DObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate17derefSceneManagerEP14QQuick3DObject(
    QQuick3DObject *obj) {
  QQuick3DObjectPrivate::derefSceneManager(obj);
}

//  void QQuick3DObjectPrivate::updateSubFocusItem(QQuick3DObject *scope,
//      bool focus)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate18updateSubFocusItemEP14QQuick3DObjectb(
    QQuick3DObjectPrivate *self,
    QQuick3DObject *scope,
    bool focus) {
  self->updateSubFocusItem(scope, focus);
}

//  void QQuick3DObjectPrivate::itemChange(QQuick3DObject::ItemChange a0,
//      const QQuick3DObject::ItemChangeData &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate10itemChangeEN14QQuick3DObject10ItemChangeERKNS0_14ItemChangeDataE(
    QQuick3DObjectPrivate *self,
    QQuick3DObject::ItemChange a0,
    const QQuick3DObject::ItemChangeData *a1) {
  self->itemChange(a0, *a1);
}

//  void QQuick3DObjectPrivate::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate12updatePolishEv(
    QQuick3DObjectPrivate *self) {
  self->updatePolish();
}

//  void QQuick3DObjectPrivate::requestSecondaryUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuick3DObjectPrivate22requestSecondaryUpdateEv(
    QQuick3DObjectPrivate *self) {
  self->requestSecondaryUpdate();
}

//  a Python function taken by a CuteQQuick3DObjectPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DObjectPrivate(
    QQuick3DObjectPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DObjectPrivate *>(self)->take(key, call);
}

//  void QQuick3DObjectPrivate::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQuick3DObjectPrivate12updatePolishEv(
    QQuick3DObjectPrivate *self) {
  self->QQuick3DObjectPrivate::updatePolish();
}

//  a QQmlListProperty<QObject> a ritual of QQuick3DObjectPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DObjectPrivate__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

//  a QQmlListProperty<QQuick3DObject> a ritual of QQuick3DObjectPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DObjectPrivate__QQmlListProperty_QQuick3DObject(
    QQmlListProperty<QQuick3DObject> *self) {
  delete self;
}

//  a QQmlListProperty<QQuickState> a ritual of QQuick3DObjectPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DObjectPrivate__QQmlListProperty_QQuickState(
    QQmlListProperty<QQuickState> *self) {
  delete self;
}

//  a QQmlListProperty<QQuickTransition> a ritual of QQuick3DObjectPrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuick3DObjectPrivate__QQmlListProperty_QQuickTransition(
    QQmlListProperty<QQuickTransition> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QVector<QQuick3DObjectPrivate::ChangeListener>
//      QQuick3DObjectPrivate::changeListeners
extern "C" Q_DECL_EXPORT
QList<QQuick3DObjectPrivate::ChangeListener> *ritual_get_21QQuick3DObjectPrivate15changeListeners(
    QQuick3DObjectPrivate *self) {
  return &self->changeListeners;
}

//  writes the data member QVector<QQuick3DObjectPrivate::ChangeListener>
//      QQuick3DObjectPrivate::changeListeners
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate15changeListeners(
    QQuick3DObjectPrivate *self,
    const QList<QQuick3DObjectPrivate::ChangeListener> *value) {
  self->changeListeners = *value;
}

//  reads the data member QQuickStateGroup *
//      QQuick3DObjectPrivate::_stateGroup
extern "C" Q_DECL_EXPORT
QQuickStateGroup *ritual_get_21QQuick3DObjectPrivate11_stateGroup(
    QQuick3DObjectPrivate *self) {
  return self->_stateGroup;
}

//  writes the data member QQuickStateGroup *
//      QQuick3DObjectPrivate::_stateGroup
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate11_stateGroup(
    QQuick3DObjectPrivate *self,
    QQuickStateGroup *value) {
  self->_stateGroup = value;
}

//  reads the data member quint32 QQuick3DObjectPrivate::dirtyAttributes
extern "C" Q_DECL_EXPORT
quint32 ritual_get_21QQuick3DObjectPrivate15dirtyAttributes(
    QQuick3DObjectPrivate *self) {
  return self->dirtyAttributes;
}

//  writes the data member quint32 QQuick3DObjectPrivate::dirtyAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate15dirtyAttributes(
    QQuick3DObjectPrivate *self,
    quint32 value) {
  self->dirtyAttributes = value;
}

//  reads the data member QQuick3DObject *
//      QQuick3DObjectPrivate::nextDirtyItem
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_get_21QQuick3DObjectPrivate13nextDirtyItem(
    QQuick3DObjectPrivate *self) {
  return self->nextDirtyItem;
}

//  writes the data member QQuick3DObject *
//      QQuick3DObjectPrivate::nextDirtyItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate13nextDirtyItem(
    QQuick3DObjectPrivate *self,
    QQuick3DObject *value) {
  self->nextDirtyItem = value;
}

//  reads the data member QQuick3DObject **
//      QQuick3DObjectPrivate::prevDirtyItem
extern "C" Q_DECL_EXPORT
QQuick3DObject **ritual_get_21QQuick3DObjectPrivate13prevDirtyItem(
    QQuick3DObjectPrivate *self) {
  return self->prevDirtyItem;
}

//  writes the data member QQuick3DObject **
//      QQuick3DObjectPrivate::prevDirtyItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate13prevDirtyItem(
    QQuick3DObjectPrivate *self,
    QQuick3DObject **value) {
  self->prevDirtyItem = value;
}

//  reads the data member int QQuick3DObjectPrivate::sceneRefCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DObjectPrivate13sceneRefCount(
    QQuick3DObjectPrivate *self) {
  return self->sceneRefCount;
}

//  writes the data member int QQuick3DObjectPrivate::sceneRefCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate13sceneRefCount(
    QQuick3DObjectPrivate *self,
    int value) {
  self->sceneRefCount = value;
}

//  reads the data member QQuick3DObject * QQuick3DObjectPrivate::parentItem
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_get_21QQuick3DObjectPrivate10parentItem(
    QQuick3DObjectPrivate *self) {
  return self->parentItem;
}

//  writes the data member QQuick3DObject * QQuick3DObjectPrivate::parentItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate10parentItem(
    QQuick3DObjectPrivate *self,
    QQuick3DObject *value) {
  self->parentItem = value;
}

//  reads the data member QList<QQuick3DObject *>
//      QQuick3DObjectPrivate::childItems
extern "C" Q_DECL_EXPORT
QList<QQuick3DObject *> *ritual_get_21QQuick3DObjectPrivate10childItems(
    QQuick3DObjectPrivate *self) {
  return &self->childItems;
}

//  writes the data member QList<QQuick3DObject *>
//      QQuick3DObjectPrivate::childItems
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate10childItems(
    QQuick3DObjectPrivate *self,
    const QList<QQuick3DObject *> *value) {
  self->childItems = *value;
}

//  reads the data member QQuick3DObject *
//      QQuick3DObjectPrivate::subFocusItem
extern "C" Q_DECL_EXPORT
QQuick3DObject *ritual_get_21QQuick3DObjectPrivate12subFocusItem(
    QQuick3DObjectPrivate *self) {
  return self->subFocusItem;
}

//  writes the data member QQuick3DObject *
//      QQuick3DObjectPrivate::subFocusItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate12subFocusItem(
    QQuick3DObjectPrivate *self,
    QQuick3DObject *value) {
  self->subFocusItem = value;
}

//  reads the data member QSSGRenderGraphObject *
//      QQuick3DObjectPrivate::spatialNode
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_get_21QQuick3DObjectPrivate11spatialNode(
    QQuick3DObjectPrivate *self) {
  return self->spatialNode;
}

//  writes the data member QSSGRenderGraphObject *
//      QQuick3DObjectPrivate::spatialNode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate11spatialNode(
    QQuick3DObjectPrivate *self,
    QSSGRenderGraphObject *value) {
  self->spatialNode = value;
}

//  reads the data member Type QQuick3DObjectPrivate::type
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::Type ritual_get_21QQuick3DObjectPrivate4type(
    QQuick3DObjectPrivate *self) {
  return self->type;
}

//  writes the data member Type QQuick3DObjectPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate4type(
    QQuick3DObjectPrivate *self,
    QQuick3DObjectPrivate::Type value) {
  self->type = value;
}

//  reads the data member FlagsT QQuick3DObjectPrivate::flags
extern "C" Q_DECL_EXPORT
QQuick3DObjectPrivate::FlagsT ritual_get_21QQuick3DObjectPrivate5flags(
    QQuick3DObjectPrivate *self) {
  return self->flags;
}

//  writes the data member FlagsT QQuick3DObjectPrivate::flags
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate5flags(
    QQuick3DObjectPrivate *self,
    QQuick3DObjectPrivate::FlagsT value) {
  self->flags = value;
}

//  reads the data member bool
//      QQuick3DObjectPrivate::secondaryUpdateRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DObjectPrivate24secondaryUpdateRequested(
    QQuick3DObjectPrivate *self) {
  return self->secondaryUpdateRequested;
}

//  writes the data member bool
//      QQuick3DObjectPrivate::secondaryUpdateRequested
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate24secondaryUpdateRequested(
    QQuick3DObjectPrivate *self,
    bool value) {
  self->secondaryUpdateRequested = value;
}

//  reads the data member bool QQuick3DObjectPrivate::componentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DObjectPrivate17componentComplete(
    QQuick3DObjectPrivate *self) {
  return self->componentComplete;
}

//  writes the data member bool QQuick3DObjectPrivate::componentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate17componentComplete(
    QQuick3DObjectPrivate *self,
    bool value) {
  self->componentComplete = value;
}

//  reads the data member bool QQuick3DObjectPrivate::preSyncNeeded
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DObjectPrivate13preSyncNeeded(
    QQuick3DObjectPrivate *self) {
  return self->preSyncNeeded;
}

//  writes the data member bool QQuick3DObjectPrivate::preSyncNeeded
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate13preSyncNeeded(
    QQuick3DObjectPrivate *self,
    bool value) {
  self->preSyncNeeded = value;
}

//  reads the data member bool QQuick3DObjectPrivate::culled
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DObjectPrivate6culled(QQuick3DObjectPrivate *self) {
  return self->culled;
}

//  writes the data member bool QQuick3DObjectPrivate::culled
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate6culled(
    QQuick3DObjectPrivate *self,
    bool value) {
  self->culled = value;
}

//  reads the data member bool QQuick3DObjectPrivate::sharedResource
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuick3DObjectPrivate14sharedResource(
    QQuick3DObjectPrivate *self) {
  return self->sharedResource;
}

//  writes the data member bool QQuick3DObjectPrivate::sharedResource
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate14sharedResource(
    QQuick3DObjectPrivate *self,
    bool value) {
  self->sharedResource = value;
}

//  reads the data member QQuick3DItem2D *
//      QQuick3DObjectPrivate::contentItem2d
extern "C" Q_DECL_EXPORT
QQuick3DItem2D *ritual_get_21QQuick3DObjectPrivate13contentItem2d(
    QQuick3DObjectPrivate *self) {
  return self->contentItem2d;
}

//  writes the data member QQuick3DItem2D *
//      QQuick3DObjectPrivate::contentItem2d
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate13contentItem2d(
    QQuick3DObjectPrivate *self,
    QQuick3DItem2D *value) {
  self->contentItem2d = value;
}

//  reads the data member int QQuick3DObjectPrivate::profilingId
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuick3DObjectPrivate11profilingId(
    QQuick3DObjectPrivate *self) {
  return self->profilingId;
}

//  writes the data member int QQuick3DObjectPrivate::profilingId
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate11profilingId(
    QQuick3DObjectPrivate *self,
    int value) {
  self->profilingId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick3D/private/qquick3dscenemanager_p.h>

//  reads the data member QPointer<QQuick3DSceneManager>
//      QQuick3DObjectPrivate::sceneManager
extern "C" Q_DECL_EXPORT
QQuick3DSceneManager *ritual_get_21QQuick3DObjectPrivate12sceneManager(
    QQuick3DObjectPrivate *self) {
  return (self->sceneManager).data();
}

//  writes the data member QPointer<QQuick3DSceneManager>
//      QQuick3DObjectPrivate::sceneManager
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuick3DObjectPrivate12sceneManager(
    QQuick3DObjectPrivate *self,
    QQuick3DSceneManager *value) {
  self->sceneManager = QPointer<QQuick3DSceneManager>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DObjectPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DObjectPrivate() {
  return new QMetaType(QMetaType::fromType<QQuick3DObjectPrivate>());
}
