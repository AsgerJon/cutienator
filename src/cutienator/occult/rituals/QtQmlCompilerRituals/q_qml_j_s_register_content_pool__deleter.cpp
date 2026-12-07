//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsregistercontent_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSRegisterContentPool::Deleter::Deleter()
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContentPool::Deleter *ritual_ZN25QQmlJSRegisterContentPool7DeleterC1Ev() {
  return new QQmlJSRegisterContentPool::Deleter();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSRegisterContentPool::Deleter::~Deleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSRegisterContentPool7DeleterD1Ev(
    QQmlJSRegisterContentPool::Deleter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSRegisterContentPool::Deleter, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSRegisterContentPool_Deleter() {
  return new QMetaType(QMetaType::fromType<QQmlJSRegisterContentPool::Deleter>());
}
