//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlReusableDelegateModelItemsPool::PoolItem::PoolItem()
extern "C" Q_DECL_EXPORT
QQmlReusableDelegateModelItemsPool::PoolItem *ritual_ZN34QQmlReusableDelegateModelItemsPool8PoolItemC1Ev() {
  return new QQmlReusableDelegateModelItemsPool::PoolItem();
}

//  reads the data member QQmlDelegateModelItem *
//      QQmlReusableDelegateModelItemsPool::PoolItem::item
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItem *ritual_get_34QQmlReusableDelegateModelItemsPool8PoolItem4item(
    QQmlReusableDelegateModelItemsPool::PoolItem *self) {
  return self->item;
}

//  writes the data member QQmlDelegateModelItem *
//      QQmlReusableDelegateModelItemsPool::PoolItem::item
extern "C" Q_DECL_EXPORT
void ritual_set_34QQmlReusableDelegateModelItemsPool8PoolItem4item(
    QQmlReusableDelegateModelItemsPool::PoolItem *self,
    QQmlDelegateModelItem *value) {
  self->item = value;
}

//  reads the data member int
//      QQmlReusableDelegateModelItemsPool::PoolItem::poolTime
extern "C" Q_DECL_EXPORT
int ritual_get_34QQmlReusableDelegateModelItemsPool8PoolItem8poolTime(
    QQmlReusableDelegateModelItemsPool::PoolItem *self) {
  return self->poolTime;
}

//  writes the data member int
//      QQmlReusableDelegateModelItemsPool::PoolItem::poolTime
extern "C" Q_DECL_EXPORT
void ritual_set_34QQmlReusableDelegateModelItemsPool8PoolItem8poolTime(
    QQmlReusableDelegateModelItemsPool::PoolItem *self,
    int value) {
  self->poolTime = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  QQmlReusableDelegateModelItemsPool::PoolItem::~PoolItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QQmlReusableDelegateModelItemsPool8PoolItemD1Ev(
    QQmlReusableDelegateModelItemsPool::PoolItem *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlReusableDelegateModelItemsPool::PoolItem, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlReusableDelegateModelItemsPool_PoolItem() {
  return new QMetaType(QMetaType::fromType<QQmlReusableDelegateModelItemsPool::PoolItem>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
