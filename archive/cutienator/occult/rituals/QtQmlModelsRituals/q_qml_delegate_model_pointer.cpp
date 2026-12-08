//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlDelegateModelPointer::QQmlDelegateModelPointer()
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointerC1Ev() {
  return new QQmlDelegateModelPointer();
}

//  QQmlDelegateModelPointer::QQmlDelegateModelPointer(const
//      QQmlDelegateModelPointer &a0)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointerC1ERKS_(
    const QQmlDelegateModelPointer *a0) {
  return new QQmlDelegateModelPointer(*a0);
}

//  QQmlDelegateModelPointer::QQmlDelegateModelPointer(QQmlDelegateModelPoint
//      er &&a0)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointerC1EOS_(
    QQmlDelegateModelPointer *a0) {
  return new QQmlDelegateModelPointer(std::move(*a0));
}

//  QQmlDelegateModelPointer &QQmlDelegateModelPointer::operator=(const
//      QQmlDelegateModelPointer &a0)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointeraSERKS_(
    QQmlDelegateModelPointer *self,
    const QQmlDelegateModelPointer *a0) {
  return &(self->operator=(*a0));
}

//  QQmlDelegateModelPointer
//      &QQmlDelegateModelPointer::operator=(QQmlDelegateModelPointer &&a0)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointeraSEOS_(
    QQmlDelegateModelPointer *self,
    QQmlDelegateModelPointer *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  QQmlDelegateModelPointer::QQmlDelegateModelPointer(QQmlInstanceModel
//      *model)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointerC1EP17QQmlInstanceModel(
    QQmlInstanceModel *model) {
  return new QQmlDelegateModelPointer(model);
}

//  QQmlDelegateModelPointer::QQmlDelegateModelPointer(QQmlDelegateModel
//      *model)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointerC1EP17QQmlDelegateModel(
    QQmlDelegateModel *model) {
  return new QQmlDelegateModelPointer(model);
}

//  QQmlDelegateModelPointer
//      &QQmlDelegateModelPointer::operator=(QQmlInstanceModel
//      *instanceModel)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointeraSEP17QQmlInstanceModel(
    QQmlDelegateModelPointer *self,
    QQmlInstanceModel *instanceModel) {
  return &(self->operator=(instanceModel));
}

//  QQmlDelegateModelPointer
//      &QQmlDelegateModelPointer::operator=(QQmlDelegateModel
//      *delegateModel)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer *ritual_ZN24QQmlDelegateModelPointeraSEP17QQmlDelegateModel(
    QQmlDelegateModelPointer *self,
    QQmlDelegateModel *delegateModel) {
  return &(self->operator=(delegateModel));
}

//  QQmlDelegateModel *QQmlDelegateModelPointer::delegateModel()
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_ZN24QQmlDelegateModelPointer13delegateModelEv(
    QQmlDelegateModelPointer *self) {
  return self->delegateModel();
}

//  QQmlInstanceModel *QQmlDelegateModelPointer::instanceModel()
extern "C" Q_DECL_EXPORT
QQmlInstanceModel *ritual_ZN24QQmlDelegateModelPointer13instanceModelEv(
    QQmlDelegateModelPointer *self) {
  return self->instanceModel();
}

//  bool QQmlDelegateModelPointer::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQmlDelegateModelPointercvbEv(
    const QQmlDelegateModelPointer *self) {
  return self->operator bool();
}

//  QQmlDelegateModelPointer::~QQmlDelegateModelPointer()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlDelegateModelPointerD1Ev(
    QQmlDelegateModelPointer *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  reads the data member QQmlInstanceModel * QQmlDelegateModelPointer::model
extern "C" Q_DECL_EXPORT
QQmlInstanceModel *ritual_get_24QQmlDelegateModelPointer5model(
    QQmlDelegateModelPointer *self) {
  return self->model;
}

//  writes the data member QQmlInstanceModel *
//      QQmlDelegateModelPointer::model
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlDelegateModelPointer5model(
    QQmlDelegateModelPointer *self,
    QQmlInstanceModel *value) {
  self->model = value;
}

//  reads the data member ConcreteType QQmlDelegateModelPointer::concrete
extern "C" Q_DECL_EXPORT
QQmlDelegateModelPointer::ConcreteType ritual_get_24QQmlDelegateModelPointer8concrete(
    QQmlDelegateModelPointer *self) {
  return self->concrete;
}

//  writes the data member ConcreteType QQmlDelegateModelPointer::concrete
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlDelegateModelPointer8concrete(
    QQmlDelegateModelPointer *self,
    QQmlDelegateModelPointer::ConcreteType value) {
  self->concrete = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlDelegateModelPointer, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDelegateModelPointer() {
  return new QMetaType(QMetaType::fromType<QQmlDelegateModelPointer>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
