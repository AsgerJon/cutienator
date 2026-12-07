//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljavascriptexpression_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljavascriptexpression_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJavaScriptExpression::DeleteWatcher::DeleteWatcher(QQmlJavaScriptExpr
//      ession *a0)
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression::DeleteWatcher *ritual_ZN24QQmlJavaScriptExpression13DeleteWatcherC1EPS_(
    QQmlJavaScriptExpression *a0) {
  return new QQmlJavaScriptExpression::DeleteWatcher(a0);
}

//  QQmlJavaScriptExpression::DeleteWatcher::~DeleteWatcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlJavaScriptExpression13DeleteWatcherD1Ev(
    QQmlJavaScriptExpression::DeleteWatcher *self) {
  delete self;
}

//  bool QQmlJavaScriptExpression::DeleteWatcher::wasDeleted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQmlJavaScriptExpression13DeleteWatcher10wasDeletedEv(
    const QQmlJavaScriptExpression::DeleteWatcher *self) {
  return self->wasDeleted();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJavaScriptExpression::DeleteWatcher::DeleteWatcher(const
//      QQmlJavaScriptExpression::DeleteWatcher &other)
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression::DeleteWatcher *ritual_ZN24QQmlJavaScriptExpression13DeleteWatcherC1ERKS0_(
    const QQmlJavaScriptExpression::DeleteWatcher *other) {
  return new QQmlJavaScriptExpression::DeleteWatcher(*other);
}

//  reads the data member QObject *
//      QQmlJavaScriptExpression::DeleteWatcher::_c
extern "C" Q_DECL_EXPORT
QObject *ritual_get_24QQmlJavaScriptExpression13DeleteWatcher2_c(
    QQmlJavaScriptExpression::DeleteWatcher *self) {
  return self->_c;
}

//  writes the data member QObject *
//      QQmlJavaScriptExpression::DeleteWatcher::_c
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJavaScriptExpression13DeleteWatcher2_c(
    QQmlJavaScriptExpression::DeleteWatcher *self,
    QObject *value) {
  self->_c = value;
}

//  reads the data member QQmlJavaScriptExpression **
//      QQmlJavaScriptExpression::DeleteWatcher::_w
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression **ritual_get_24QQmlJavaScriptExpression13DeleteWatcher2_w(
    QQmlJavaScriptExpression::DeleteWatcher *self) {
  return self->_w;
}

//  writes the data member QQmlJavaScriptExpression **
//      QQmlJavaScriptExpression::DeleteWatcher::_w
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJavaScriptExpression13DeleteWatcher2_w(
    QQmlJavaScriptExpression::DeleteWatcher *self,
    QQmlJavaScriptExpression **value) {
  self->_w = value;
}

//  reads the data member QQmlJavaScriptExpression *
//      QQmlJavaScriptExpression::DeleteWatcher::_s
extern "C" Q_DECL_EXPORT
QQmlJavaScriptExpression *ritual_get_24QQmlJavaScriptExpression13DeleteWatcher2_s(
    QQmlJavaScriptExpression::DeleteWatcher *self) {
  return self->_s;
}

//  writes the data member QQmlJavaScriptExpression *
//      QQmlJavaScriptExpression::DeleteWatcher::_s
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJavaScriptExpression13DeleteWatcher2_s(
    QQmlJavaScriptExpression::DeleteWatcher *self,
    QQmlJavaScriptExpression *value) {
  self->_s = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJavaScriptExpression::DeleteWatcher, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJavaScriptExpression_DeleteWatcher() {
  return new QMetaType(QMetaType::fromType<QQmlJavaScriptExpression::DeleteWatcher>());
}
