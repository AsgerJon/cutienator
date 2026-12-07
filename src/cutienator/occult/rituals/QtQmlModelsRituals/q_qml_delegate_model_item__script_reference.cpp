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

//  QQmlDelegateModelItem::ScriptReference::ScriptReference(QQmlDelegateModel
//      Item *item)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItem::ScriptReference *ritual_ZN21QQmlDelegateModelItem15ScriptReferenceC1EPS_(
    QQmlDelegateModelItem *item) {
  return new QQmlDelegateModelItem::ScriptReference(item);
}

//  QQmlDelegateModelItem::ScriptReference::~ScriptReference()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlDelegateModelItem15ScriptReferenceD1Ev(
    QQmlDelegateModelItem::ScriptReference *self) {
  delete self;
}

//  QQmlDelegateModelItem *QQmlDelegateModelItem::ScriptReference::data()
//      const
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItem *ritual_ZNK21QQmlDelegateModelItem15ScriptReference4dataEv(
    const QQmlDelegateModelItem::ScriptReference *self) {
  return self->data();
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  reads the data member QQmlDelegateModelItem *
//      QQmlDelegateModelItem::ScriptReference::item
extern "C" Q_DECL_EXPORT
QQmlDelegateModelItem *ritual_get_21QQmlDelegateModelItem15ScriptReference4item(
    QQmlDelegateModelItem::ScriptReference *self) {
  return self->item;
}

//  writes the data member QQmlDelegateModelItem *
//      QQmlDelegateModelItem::ScriptReference::item
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlDelegateModelItem15ScriptReference4item(
    QQmlDelegateModelItem::ScriptReference *self,
    QQmlDelegateModelItem *value) {
  self->item = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlDelegateModelItem::ScriptReference, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDelegateModelItem_ScriptReference() {
  return new QMetaType(QMetaType::fromType<QQmlDelegateModelItem::ScriptReference>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
