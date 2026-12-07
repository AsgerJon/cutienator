//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool operator==(Object a, Object b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content6ObjectES1_(
    const QQmlJSMetaPropertyBinding::Content::Object *a,
    const QQmlJSMetaPropertyBinding::Content::Object *b) {
  return operator==(*a, *b);
}

//  bool operator!=(Object a, Object b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content6ObjectES1_(
    const QQmlJSMetaPropertyBinding::Content::Object *a,
    const QQmlJSMetaPropertyBinding::Content::Object *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::Object::Object()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::Object *ritual_ZN25QQmlJSMetaPropertyBinding7Content6ObjectC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::Object();
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::Object::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content6Object8typeName(
    QQmlJSMetaPropertyBinding::Content::Object *self) {
  return new QString(self->typeName);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::Object::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content6Object8typeName(
    QQmlJSMetaPropertyBinding::Content::Object *self,
    const QString *value) {
  self->typeName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::Object::~Object()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content6ObjectD1Ev(
    QQmlJSMetaPropertyBinding::Content::Object *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::Object, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_Object() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::Object>());
}
