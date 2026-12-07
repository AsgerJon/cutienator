//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  LeftHandSideExpression
//      *QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::LeftHandSideExpression *ritual_ZN6QQmlJS3AST22LeftHandSideExpression26leftHandSideExpressionCastEv(
    QQmlJS::AST::LeftHandSideExpression *self) {
  return self->leftHandSideExpressionCast();
}

//  LeftHandSideExpression
//      *QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::LeftHandSideExpression *ritual_own_ZN6QQmlJS3AST22LeftHandSideExpression26leftHandSideExpressionCastEv(
    QQmlJS::AST::LeftHandSideExpression *self) {
  return self->QQmlJS::AST::LeftHandSideExpression::leftHandSideExpressionCast();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::LeftHandSideExpression, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_LeftHandSideExpression() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::LeftHandSideExpression>());
}
