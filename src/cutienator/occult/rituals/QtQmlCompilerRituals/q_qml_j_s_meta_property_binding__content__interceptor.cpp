//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool operator==(Interceptor a, Interceptor b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content11InterceptorES1_(
    const QQmlJSMetaPropertyBinding::Content::Interceptor *a,
    const QQmlJSMetaPropertyBinding::Content::Interceptor *b) {
  return operator==(*a, *b);
}

//  bool operator!=(Interceptor a, Interceptor b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content11InterceptorES1_(
    const QQmlJSMetaPropertyBinding::Content::Interceptor *a,
    const QQmlJSMetaPropertyBinding::Content::Interceptor *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::Interceptor::Interceptor()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::Interceptor *ritual_ZN25QQmlJSMetaPropertyBinding7Content11InterceptorC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::Interceptor();
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::Interceptor::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content11Interceptor8typeName(
    QQmlJSMetaPropertyBinding::Content::Interceptor *self) {
  return new QString(self->typeName);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::Interceptor::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content11Interceptor8typeName(
    QQmlJSMetaPropertyBinding::Content::Interceptor *self,
    const QString *value) {
  self->typeName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::Interceptor::~Interceptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content11InterceptorD1Ev(
    QQmlJSMetaPropertyBinding::Content::Interceptor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::Interceptor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_Interceptor() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::Interceptor>());
}
