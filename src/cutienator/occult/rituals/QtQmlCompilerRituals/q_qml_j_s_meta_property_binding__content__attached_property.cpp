//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(AttachedProperty a, AttachedProperty b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content16AttachedPropertyES1_(
    const QQmlJSMetaPropertyBinding::Content::AttachedProperty *a,
    const QQmlJSMetaPropertyBinding::Content::AttachedProperty *b) {
  return operator==(*a, *b);
}

//  bool operator!=(AttachedProperty a, AttachedProperty b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content16AttachedPropertyES1_(
    const QQmlJSMetaPropertyBinding::Content::AttachedProperty *a,
    const QQmlJSMetaPropertyBinding::Content::AttachedProperty *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::AttachedProperty::AttachedProperty()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::AttachedProperty *ritual_ZN25QQmlJSMetaPropertyBinding7Content16AttachedPropertyC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::AttachedProperty();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::AttachedProperty::~AttachedProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content16AttachedPropertyD1Ev(
    QQmlJSMetaPropertyBinding::Content::AttachedProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::AttachedProperty, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_AttachedProperty() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::AttachedProperty>());
}
